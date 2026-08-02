from functools import cache
from typing import List


class Solution:
    def stoneGame(self, nums: List[int]) -> bool:
        @cache
        def dfs(i: int, j: int) -> int:
            if i == j:
                return nums[i]

            return max(nums[i] - dfs(i + 1, j), nums[j] - dfs(i, j - 1))

        ans = dfs(0, len(nums) - 1)
        dfs.cache_clear()
        return ans >= 0


class Solution:
    def stoneGame(self, nums: List[int]) -> bool:
        return True


# 如果 len(nums) 非偶数， 则为 leetcode No486