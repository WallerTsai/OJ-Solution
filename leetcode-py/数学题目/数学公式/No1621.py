from math import comb




# f(i, j) = 用点 [0, i-1] 构造 j 条线段的方式数
# 边界：f(0, j) = 0 (j >= 1); f(i, 0) = 1
# 转移：点 i-1 未覆盖 则f(i, j) = f(i-1, j)
#       点 i-1 被覆盖  则f(i, j) = sum_{x=0}^{i-1} f(x, j-1)
# 两种情况存在

class Solution:
    # 填表法
    def numberOfSets(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        dp = [[0] * (k + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = 1

        # tips: 先枚举 j 后 枚举 i 可以使用前缀和优化 sum_{x = 0} ^ {i - 1}f(x, j - 1) 这一部分
        for j in range(1, k + 1):
            pre = [0] * (n + 1)
            pre[0] = dp[0][j - 1]
            for i in range(1, n + 1):
                pre[i] = (pre[i - 1] + dp[i][j - 1]) % MOD

            for i in range(1, n + 1):
                dp[i][j] = (dp[i - 1][j] + pre[i - 1]) % MOD

        return dp[n][k]

        










class Solution:
    # 数学
    def numberOfSets(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        return comb(n + k - 1, 2 * k) % MOD