from collections import deque
from itertools import pairwise


class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        direction = (-1, 0, 1, 0, -1)   # 偷学自 https://leetcode.cn/u/lcbin/

        m, n = len(grid), len(grid[0])
        
        def bfs(x: int, y: int) -> bool:

            grid[x][y] = 1

            closed = True
            if x == 0 or y == 0 or x == m - 1 or y == n - 1:
                closed = False

            for dx, dy in pairwise(direction):
                nx, ny = x + dx, y + dy

                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 0:
                    if not bfs(nx, ny):
                        closed = False
        
            return closed
        
        ans = 0
        for x in range(m):
            for y in range(n):
                if grid[x][y] == 0 and bfs(x, y):
                    ans += 1

        return ans


class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        DIR = ((0, 1), (1, 0), (0, -1), (-1, 0))

        def bfs(x: int, y: int) -> None:
            if grid[x][y] == 1:
                return

            grid[x][y] = 1
            q = deque([(x, y)])

            while q:
                x, y = q.popleft()
                for dx, dy in DIR:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 0:
                        grid[nx][ny] = 1
                        q.append((nx, ny))

        for x in range(m):
            bfs(x, 0)
            bfs(x, n - 1)
        for y in range(n):
            bfs(0, y)
            bfs(m - 1, y)

        ans = 0
        for x in range(1, m - 1):
            for y in range(1, n - 1):
                if grid[x][y] == 0:
                    ans += 1
                    bfs(x, y)

        return ans
        