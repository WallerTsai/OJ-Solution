from collections import defaultdict
from heapq import heapify, heappop


# Hierholzer 算法

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:

        loc = defaultdict(list)
        for u, v in tickets:
            loc[u].append(v)
        for u in loc:
            heapify(loc[u])

        li = []
        def dfs(x) -> None:
            # 细细品尝，非常美妙
            # while 跳出的时候就说明后面的已经走通了
            while loc[x]:
                nx = heappop(loc[x])
                dfs(nx)
            li.append(x)

        dfs("JFK")

        return li[::-1]


# 边版：每条边递归处理后，记这条边 ： No2097
# 点版：每次调用退出前，记这个点 : 本题


class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        loc = defaultdict(list)
        for u, v in tickets:
            loc[u].append(v)
        for u in loc:
            loc[u].sort(reverse=True)

        stack = ["JFK"]
        ans = []
        while stack:
            nx_loc = loc[stack[-1]]
            if nx_loc:
                stack.append(nx_loc.pop())
            else:
                ans.append(stack.pop())

        ans.reverse()

        return ans