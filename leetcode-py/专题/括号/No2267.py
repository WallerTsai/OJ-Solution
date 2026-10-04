from functools import cache
from typing import List


class Solution:
    def hasValidPath(self, grid: List[List[str]]) -> bool:
        m, n = len(grid), len(grid[0])

        @cache
        def dfs(i: int, j: int, cnt: int):
            if i == m - 1 and j == n - 1:
                if cnt == 1 and grid[i][j] == ')':
                    return True
                return False

            if grid[i][j] == '(':
                cnt += 1
            else:
                cnt -= 1

            if cnt < 0:
                return False

            return (i < m - 1 and dfs(i + 1, j, cnt)) or (j < n - 1 and dfs(i, j + 1, cnt))


        ans = dfs(0, 0, 0)
        dfs.cache_clear()

        return ans

        
        