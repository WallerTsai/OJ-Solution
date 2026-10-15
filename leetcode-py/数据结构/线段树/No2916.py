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