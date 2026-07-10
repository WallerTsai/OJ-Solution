from collections import defaultdict
from heapq import heappop, heappush
from math import inf
from typing import List


class Solution:
    def minimumTime(self, n: int, edges: List[List[int]], disappear: List[int]) -> List[int]:
        g = defaultdict(list)
        for u, v, w in edges:
            g[u].append((w, v))
            g[v].append((w, u))

        res = [inf] * n
        res[0] = 0
        hq = [(0, 0)]

        while hq:
            w, u = heappop(hq)

            if w > res[u]:
                continue

            for dw, v in g[u]:
                nx_w = w + dw
                if nx_w < disappear[v] and nx_w < res[v]:
                    res[v] = nx_w
                    heappush(hq, (nx_w, v))

        return [x if x != inf else -1 for x in res]
            
