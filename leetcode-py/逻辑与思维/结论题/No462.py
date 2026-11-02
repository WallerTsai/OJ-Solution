from typing import List


class Solution:
    # 数学经典结论
    # 中位数最小化绝对偏差之和
    def minMoves2(self, nums: List[int]) -> int:
        nums.sort()
        mid = nums[len(nums) // 2]
        return sum(abs(x - mid) for x in nums)

