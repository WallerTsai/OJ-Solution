class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for i, row in enumerate(land):
            for j, x in enumerate(row):
                if x == 0:
                    continue
                if i > 0 and land[i - 1][j] == 1:
                    continue
                if j > 0 and land[i][j - 1] == 1:
                    continue

                a, b = i, j
                while a < m - 1 and land[a + 1][j] == 1:
                    a += 1
                while b < n - 1 and land[i][b + 1] == 1:
                    b += 1

                ans.append([i, j, a, b])

        return ans


