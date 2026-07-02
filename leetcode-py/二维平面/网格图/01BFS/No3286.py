from collections import deque
from math import inf
from typing import List


class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        DIR =  (1, 0), (0, 1), (-1, 0), (0, -1)
        m, n = len(grid), len(grid[0])

        dis = [[inf] * n for _ in range(m)]
        dis[0][0] = grid[0][0]
        dq = deque([(0, 0)])
        while True:
            x, y = dq.popleft()
            if dis[x][y] >= health:
                return False
            
            if x == m - 1 and y == n - 1:
                return True
            
            for dx, dy in DIR:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n:
                    w = grid[nx][ny]
                    if dis[x][y] + w < dis[nx][ny]:
                        dis[nx][ny] = dis[x][y] + w
                        if w == 0:
                            dq.appendleft((nx, ny))
                        else:
                            dq.append((nx, ny))

            