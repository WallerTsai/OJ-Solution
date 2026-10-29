from heapq import heapify, heappop, heappush
from typing import List


class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        pass




class Solution:
    # 灵神
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])
        h = []
        for i, row in enumerate(heightMap):
            for j, height in enumerate(row):
                if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                    h.append((height, i, j))
                    row[j] = -1  # 标记 (i,j) 访问过
        heapify(h)

        ans = 0
        while h:
            min_height, i, j = heappop(h)  # min_height 是木桶的短板
            for x, y in (i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j):
                if 0 <= x < m and 0 <= y < n and heightMap[x][y] >= 0:  # (x,y) 没有访问过
                    # 如果 (x,y) 的高度小于 min_height，那么接水量为 min_height - heightMap[x][y]
                    ans += max(min_height - heightMap[x][y], 0)
                    # 给木桶新增一块高为 max(min_height, heightMap[x][y]) 的木板
                    heappush(h, (max(min_height, heightMap[x][y]), x, y))
                    heightMap[x][y] = -1  # 标记 (x,y) 访问过
        return ans



class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        m, n = len(heightMap), len(heightMap[0])

        hq = []
        for i in range(m):
            hq.append((heightMap[i][0], i, 0))
            hq.append((heightMap[i][n - 1], i, n - 1))
            heightMap[i][0] = heightMap[i][n - 1] = -1

        for j in range(n):
            hq.append((heightMap[0][j], 0, j))
            hq.append((heightMap[m - 1][j], m - 1, j))
            heightMap[0][j] = heightMap[m - 1][j] = -1

        heapify(hq)

        ans = 0
        DIR = (1, 0), (0, 1), (-1, 0), (0, -1)
        while hq:
            min_height, x, y = heappop(hq)
            for dx, dy in DIR:
                nx, ny = x + dx, y + dy

                if nx < 0 or nx >= m or ny < 0 or ny >= n or heightMap[nx][ny] < 0:
                    continue

                ans += max(min_height - heightMap[nx][ny], 0)
                heappush(hq, (max(min_height, heightMap[nx][ny]), nx, ny))
                heightMap[nx][ny] = -1

        return ans