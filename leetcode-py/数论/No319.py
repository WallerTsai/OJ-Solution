# 显然和因数有关,因为 n 的范围 为[0, 10 ** 9],推测存在复杂度 < O(n) 的解法，猜测是数学

# 问题可以转换成在[1, n] 内 有多少个数他的因数为奇数
# 假设 k 为 x 的因数，那么 x / k 也一定为 x 的因数
# 出现因数的情况就是 k == x / k
# 也就是 x 为 完全平方数
# 根据数论推论，[1,n] 中完全平方数的个数为 ⌊ sqrt(n) ⌋

from math import sqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))



