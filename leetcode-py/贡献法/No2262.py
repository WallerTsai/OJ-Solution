class Solution:
    # 灵神
    def appealSum(self, s: str) -> int:
        n = len(s)
        record = dict()

        ans = 0
        for i, ch in enumerate(s):
            # left = -1 if ch not in record else record[ch]
            left = record.get(ch, -1)
            right = n
            ans += (i - left) * (right - i)
            record[ch] = i

        return ans


class Solution:
    # 以增量视角考虑
    def appealSum(self, s: str) -> int:
        last = {}
        ans = sum_g = 0
        for i, c in enumerate(s):
            sum_g += i - last.get(c, -1)  # 将提示 2-2 中的两种情况合并成一个公式
            ans += sum_g
            last[c] = i
        return ans


# v2.0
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

class Solution:
    # 维护每个字母的贡献
    def appealSum(self, s: str) -> int:
        bit = FenwickTreeSum(26)
        ans = 0

        for i, ch in enumerate(s):
            k = ord(ch) - ord('a')

            old = bit.query(k, k)
            bit.add(k, i + 1 - old)

            ans += bit.pre(25)

        return ans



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


class Solution:
    # 树状数组差分，两棵树
    def appealSum(self, s: str) -> int:
        # 比较难
        # pass