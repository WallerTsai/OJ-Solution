from math import inf
from typing import List
from collections import defaultdict
from heapq import heappop, heappush

class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        g = defaultdict(list)
        for u, v, s, e in edges:
            g[u].append((v, s, e))

        dis = [inf] * n
        dis[0] = 0
        hq = [(0, 0)]

        while hq:
            w, u = heappop(hq)

            if w > dis[u]:
                continue

            if u == n - 1:
                return w
            
            for v, s, e in g[u]:
                if w > e:
                    continue
                nx_w = max(w, s) + 1
                if nx_w < dis[v]:
                    dis[v] = nx_w
                    heappush(hq, (nx_w, v))

        return -1
