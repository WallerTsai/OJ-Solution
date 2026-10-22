from math import inf
from heapq import heappop,heappush

n,m,k = map(int,input().split())

# 应该考虑邻接矩阵的
g = [[] for _ in range(n)]
for _ in range(m):
    u,v,w = map(int,input().split())
    g[u-1].append((v-1,w,-1))
    g[v-1].append((u-1,w,-1))

used = [False] * k
special = []
for i in range(k):
    v,d = map(int,input().split())
    g[0].append((v-1,d,i))
    special.append((v,d))

# Dijkstra最短路径算法：堆实现
distance = [inf] * n
distance[0] = 0

hq = [(0,0)]
while hq:
    d,u = heappop(hq)
    if d > distance[u]:
        continue
    for v, w,f in g[u]:
        new_d = d + w
        if new_d < distance[v]:
            distance[v] = new_d
            heappush(hq,(new_d,v))
            if f != -1:
                used[f] = True
cnt = 0
for i,(v,d) in enumerate(special):
    if distance[v-1] < d:
        cnt += 1
    elif distance[v-1] == d and not used[i]:
        cnt += 1

print(cnt)
# print(sum(1 for u in used if not u))