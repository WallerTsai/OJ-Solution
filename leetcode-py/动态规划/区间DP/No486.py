from functools import cache
from typing import List


class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        # dp[i][j]=max(nums[i]−dp[i+1][j],nums[j]−dp[i][j−1])
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        for i, num in enumerate(nums):
            dp[i][i] = num

        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                dp[i][j] = max(nums[i] - dp[i + 1][j], nums[j] - dp[i][j - 1])
        
        return dp[0][n -1] >= 0



# 2026年8月1日
class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        
        @cache
        def dfs(i: int, j: int) -> int:
            if i == j:
                return nums[i]

            return max(nums[i] - dfs(i + 1, j), nums[j] - dfs(i, j - 1))

        ans = dfs(0, len(nums) - 1)
        dfs.cache_clear()
        return ans >= 0


# 较难