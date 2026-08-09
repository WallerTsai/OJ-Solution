from functools import cache
from math import inf
from typing import List


class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = piles[i] + suf[i + 1]

        @cache
        def dfs(i: int, M: int) -> int:
            if i + 2 * M >= n:
                return suf[i]

            nx = inf
            for j in range(1, 2 * M + 1):
                nx = min(nx, dfs(i + j, max(M, j)))

            return suf[i] - nx

        return dfs(0, 1)




        