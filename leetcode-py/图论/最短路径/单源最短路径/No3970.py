from collections import defaultdict
from heapq import heappop, heappush
from math import inf
from typing import List


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        g = defaultdict(list)
        for u, v, d in edges:
            g[u].append((v, d))

        dis = defaultdict(lambda: inf)

        hq = [(0, 0, 1)]
        while hq:
            d, u, cnt = heappop(hq)
            if u == n - 1:
                return d

            if d > dis[(u, cnt)]:
                continue

            for v, w in g[u]:
                nx_cnt = 1 if labels[v] != labels[u] else cnt + 1
                nx_d = d + w
                if nx_cnt <= k and nx_d < dis[(v, nx_cnt)]:
                    dis[(v, nx_cnt)] = nx_d
                    heappush(hq, (nx_d, v, nx_cnt))

        return -1


class Solution:
    # leetcode 大佬
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        g = [[] for _ in range(n)]
        for x, y, w in edges:
            g[x].append((y, w))
        mn = [k + 1] * n
        h = [(0, 1, 0)]
        while h:
            d, cnt, x = heappop(h)
            if x == n - 1:
                return d
            if cnt >= mn[x]:
                continue
            mn[x] = cnt
            for y, w in g[x]:
                new_cnt = 1 if labels[y] != labels[x] else cnt + 1
                if new_cnt < mn[y]:
                    heappush(h, (d + w, new_cnt, y))
        return -1
