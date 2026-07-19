from typing import List
import numpy as np


class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        res = [[None] * n for _ in range(m)]

        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                a, b = divmod( (i * n + j + k) % (m * n), n)
                res[a][b] = x

        return res


class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        li = np.array(grid)

        li = li.flatten()
        li = li[-k:] + li[:-k]  # '+' 在numpy是相加
        
        res = li.reshape(m, n)

        return res.tolist() # 错误
    

class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        return np.roll(np.array(grid), k).tolist()
