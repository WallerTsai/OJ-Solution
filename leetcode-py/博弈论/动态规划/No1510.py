from math import isqrt
class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        dp = [False] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = any(not dp[i - pow(x, 2)] for x in range(1, isqrt(i) + 1))
        return dp[-1]