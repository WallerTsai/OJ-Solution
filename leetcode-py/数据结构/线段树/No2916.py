# v2.0
from typing import List


class FenwickTreeSum:
    @staticmethod
    def lowbit(x):
        # 已弃用
        return x & -x   

    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)

    # 添加值
    def add(self, index: int, val: int) -> None:
        index += 1
        while index <= self.n:
            self.tree[index] += val
            index += index & -index

    # 求前缀和
    def pre(self, index: int) -> int:
        index += 1
        res = 0
        while index > 0:
            res += self.tree[index]
            index &= index - 1  
        return res

    # 求区间和
    def query(self, left: int, right: int) -> int:
        if right < left:
            return 0
        return self.pre(right) - self.pre(left - 1)

# 枚举右端点 i 
# 定义 a[l] 表示 nums[l: i + 1] 中不同元素的数量
# 求： cur = sum{i, l = 0}(a[l] ** 2)

# 添加 x = nums[i], 假设他上次出现位置是 p
# 那么
# l <= p: 元素数量不变
# p < l <= i: 元素数量 + 1， 也就是a[p + 1] 到 a[i] 全 + 1

# 因为 (x + 1) ** 2 - x ** 2 = 2x + 1
# 所以 a[l, i] 全 + 1 那么 cur += 2 * sum{l, i}(a[l]) + (i - l + 1)

# 维护 a[l, i] 全 + 1 很显然使用 差分 d
# d[0] = a[0]
# d[j] = a[j]-a[j-1]  (j≥ 1)  

# 有需要维护 S(i)=a[0]+a[1]+⋯+a[i]
# a[0] = d[0]
# a[1] = d[0]+d[1]
# a[2] = d[0]+d[1]+d[2]
# S(2) = 3d[0]+2d[1]+d[2]

# 使用两个 树状数组
# bit1：维护 d[j]
# bit2：维护 j * d[j]

# 组合一下 s[i] = (i + 1) * bit1.pre(i) - bit2.pre(i)

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        MOD = 10 **9 + 7

        bit1 = FenwickTreeSum(n)
        bit2 = FenwickTreeSum(n)

        last = dict()
        ans = cur = 0

        def add(left, right, val):
            bit1.add(left, val)
            bit2.add(left, left * val)

            if right + 1 < n:
                bit1.add(right +  1, -val)
                bit2.add(right + 1, -(right + 1) * val)

        def pre(right):
            return (right + 1) * bit1.pre(right) - bit2.pre(right)

        for i, x in enumerate(nums):
            left = last.get(x, -1) + 1

            s = pre(i) - pre(left - 1)

            cur += 2 * s + (i - left + 1)

            add(left, i, 1)
            last[x] = i

            ans += cur
            ans %= MOD

        return ans


class Solution:
    # 参考了灵神 和 模板
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        MOD = 10 **9 + 7

        size = 1 << (n - 1).bit_length()
        tree = [0] * (2 * size)
        lazy = [0] * (2 * size)

        # 单纯自上而下
        # 左闭右开
        def query_and_add(o, l, r, ll, rl):
            # 完全覆盖
            if l <= ll and r >= rl:
                res = tree[o]
                tree[o] += rl - ll
                lazy[o] += 1
                return res

            mid = (ll + rl) // 2
            lo = o * 2
            ro = lo + 1

            t = lazy[o]
            if t:
                tree[lo] += t * (mid - ll)
                tree[ro] += t * (rl - mid)

                lazy[lo] += t
                lazy[ro] += t

                lazy[o] = 0

            res = 0

            if l < mid:
                res += query_and_add(lo, l, r, ll, mid)

            if r > mid:
                res += query_and_add(ro, l, r, mid, rl)

            tree[o] = tree[lo] + tree[ro]

            return res


        last = dict()
        ans = cur = 0

        for i, x in enumerate(nums):
            l = last.get(x, -1) + 1
            r = i + 1

            old = query_and_add(1, l, r, 0, size)

            cur = (cur + 2 * old + r - l) % MOD
            ans = (ans + cur) % MOD

            last[x] = i

        return ans


# 基本模板
# 自用模板
class LazySegmentTree:
    __slots__ = ('op', 'e', 'mapping', 'composition', 'id', 
                 'n', 'height', 'size', 'tree', 'lazy')

    def __init__(self, op, e, mapping, composition, id_, v):
        self.op = op
        self.e = e
        self.mapping = mapping
        self.composition = composition
        self.id = id_

        if isinstance(v, int): v = [e] * v
        
        self.n = len(v)
        self.height = (self.n - 1).bit_length()
        self.size = 1 << self.height
        self.tree = [e] * (2 * self.size)
        self.lazy = [self.id] * self.size
        tree = self.tree
        size = self.size
        for i in range(self.n): tree[size + i] = v[i]
        for i in range(size - 1, 0, -1): self._pushup(i)

    def _pushup(self, k):
        self.tree[k] = self.op(self.tree[2 * k], self.tree[2 * k + 1])

    def _apply_lazy(self, k, f):
        self.tree[k] = self.mapping(f, self.tree[k])
        if k < self.size:
            self.lazy[k] = self.composition(f, self.lazy[k])

    def _pushdown(self, k):
        f = self.lazy[k]
        if f != self.id:
            self._apply_lazy(2 * k, f)
            self._apply_lazy(2 * k + 1, f)
            self.lazy[k] = self.id

    def query(self, left, right):
        if left == right: return self.e
        left += self.size
        right += self.size
        for i in range(self.height, 0, -1):
            if ((left >> i) << i) != left: self._pushdown(left >> i)
            if ((right >> i) << i) != right: self._pushdown((right - 1) >> i)
        sml, smr = self.e, self.e
        op, tree = self.op, self.tree
        while left < right:
            if left & 1:
                sml = op(sml, tree[left])
                left += 1
            if right & 1:
                right -= 1
                smr = op(tree[right], smr)
            left >>= 1
            right >>= 1
        return self.op(sml, smr)

    def update(self, left, right, f):
        if left == right: return
        left += self.size
        right += self.size
        for i in range(self.height, 0, -1):
            if ((left >> i) << i) != left: self._pushdown(left >> i)
            if ((right >> i) << i) != right: self._pushdown((right - 1) >> i)
        l2, r2 = left, right
        while left < right:
            if left & 1:
                self._apply_lazy(left, f)
                left += 1
            if right & 1:
                right -= 1
                self._apply_lazy(right, f)
            left >>= 1
            right >>= 1
        left, right = l2, r2
        for i in range(1, self.height + 1):
            if ((left >> i) << i) != left: self._pushup(left >> i)
            if ((right >> i) << i) != right: self._pushup((right - 1) >> i)

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)

        seg = LazySegmentTree(
            op=lambda a, b: (
                a[0] + b[0],
                a[1] + b[1]
            ),
            e=(0, 0),
            mapping=lambda f, s: (
                s[0] + f * s[1],
                s[1]
            ),
            composition=lambda new, old: new + old,
            id_=0,

            # 初始值为 0，长度为 1
            v=[(0, 1)] * n
        )

        last = {}
        cur = 0
        ans = 0

        for i, x in enumerate(nums):
            l = last.get(x, -1) + 1
            r = i + 1

            old_sum = seg.query(l, r)[0]

            seg.update(l, r, 1)

            cur = (cur + 2 * old_sum + r - l) % MOD
            ans = (ans + cur) % MOD

            last[x] = i

        return ans
    