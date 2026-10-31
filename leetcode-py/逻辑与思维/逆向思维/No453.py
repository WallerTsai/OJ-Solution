from itertools import count, pairwise
from typing import List


class Solution:
    def minMoves(self, nums: List[int]) -> int:
        if all(x == y for x, y in pairwise(nums)):
            return 0

        n = len(nums)
        mx =  max(nums)
        total = sum(nums)

        for i in count(mx):
            if (i * n - total) % (n - 1) == 0:
                return (i * n - total) // (n - 1)   # 错误

"""
1. 逆向思维
    题目只是要求 n 个数相等
    n 个数 有 n - 1 变大 可以转换成 1 个变小
    mn = min(nums)
    ans = (nums[0] - mn) + (nums[1] - mn) + ...... + (nums[n - 1] - mn)
        = sum(nums) - mn * n

2. 正向思维
    假设结果全部为 T, 每个数被加的次数为x_i
    T = nums[i] + x_i 
    x_i = T - nums[i]
    sum(x) = k * (n - 1) = T * n - sum(nums)

    k = (T * n - sum(nums)) // (n - 1)

    limit: x_i >= 0, T >= max(nums), x_i <= k

    k >= x_i = T - nums[i]对所有 i 成立
    k >= T - mn

    由 k = (T * n - sum(nums)) // (n - 1) 和 k >= T - mn 可以推出
    T >= sum(nums) - (n - 1) * mn

    所以 T_min = sum(nums) - (n-1) * m

    ans = k = (n*T_min - sum) / (n-1)
                = (n*(sum - (n-1)*mn) - sum) / (n-1)
                = ((n-1)*sum - n*(n-1)*mn) / (n-1)
                = sum(nums) - mn * n
"""

class Solution:
    def minMoves(self, nums: List[int]) -> int:
        return sum(nums) - min(nums) * len(nums)


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0

        sum_nums = sum(nums)
        T = max(nums)                     

        while (n * T - sum_nums) % (n - 1) != 0:
            T += 1

        return (n * T - sum_nums) // (n - 1)    # 错误


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 0

        sum_nums = sum(nums)
        mn = min(nums)

        T_min = sum_nums - (n - 1) * mn

        return (n * T_min - sum_nums) // (n - 1)
        




        