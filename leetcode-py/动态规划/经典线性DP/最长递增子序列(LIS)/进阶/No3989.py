from typing import List


class Solution:
    def maxConsistentColumns(self, grid: List[List[int]], limit: int) -> int:
        m, n = len(grid), len(grid[0])

        dp = [[False] * n for _ in range(n)]
        for i in range(1, n):
            for j in range(i):
                if all(abs(row[i] - row[j]) <= limit for row in grid):
                    dp[i][j] = True
                    dp[j][i] = True

        cnt = [1] * n
        for i in range(1, n):
            for j in range(i):
                if not dp[i][j]:
                    continue

                if cnt[j] + 1 >= cnt[i]:
                    cnt[i] = cnt[j] + 1

        return max(cnt)


class Solution:
    def maxConsistentColumns(self, grid: list[list[int]], limit: int) -> int:
        n = len(grid[0])
        f = [0] * n
        for i in range(n):
            mx = 0
            for j in range(i - 1, -1, -1): 
                if f[j] > mx and all(abs(row[i] - row[j]) <= limit for row in grid):
                    mx = f[j]
            f[i] = mx + 1
        return max(f)