from heapq import heapify, heappop, heappush
from typing import List

# 这道题目有点类似于 线程池调度器
class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        idle = [(w, i) for i, w in enumerate(servers)]
        busy = []

        heapify(idle)

        n = len(tasks)
        res = [-1] * n

        cur = 0
        
        for i, t in enumerate(tasks):
            cur = max(cur, i)

            while busy and busy[0][0] <= cur:
                limit, id = heappop(busy)
                heappush(idle, (servers[id], id))

            if not idle:
                cur = busy[0][0]
                while busy and busy[0][0] <= cur:
                    limit, id = heappop(busy)
                    heappush(idle, (servers[id], id))

            w, id = heappop(idle)
            heappush(busy, (cur + t, id))
            res[i] = id        

        return res