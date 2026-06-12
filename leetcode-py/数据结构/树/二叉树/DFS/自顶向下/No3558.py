from collections import defaultdict
from typing import List


class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        MOD = 10 ** 9 + 7
        g = defaultdict(list)

        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        def dfs(u: int, pre: int):
            res = 0
            for v in g[u]:
                if v == pre:
                    continue
                res = max(res, dfs(v, u) + 1)

            return res
        
        ans = dfs(1, -1)
        return pow(2, ans - 1, MOD)


