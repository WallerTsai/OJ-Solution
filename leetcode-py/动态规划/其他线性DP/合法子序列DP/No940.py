class Solution:
    def distinctSubseqII(self, s: str) -> int:
        # 这里有个关键点：能不能想到转化分别统计以 ‘a’,‘b’,⋯,‘z’ 结尾的不同子序列的个数
        MOD = 10 ** 9 + 7
        dp = [[0] * 26 for _ in range(len(s) + 1)]
        for i, ch in enumerate(s):
            x = ord(ch) - ord('a')
            dp[i + 1] = dp[i][:]
            dp[i + 1][x] = (sum(dp[i]) + 1) % MOD

        return sum(dp[len(s)]) % MOD