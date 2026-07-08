from bisect import bisect_left
from itertools import pairwise
from typing import List


# 自用第四版并查集
class UnionFind:
    __slots__ = ["parent", "rank", "block_size", "block_count", "dis"]
    def __init__(self, n: int, base: int = 0):
        """
        base = 0: 节点编号 0 ~ n - 1
        base = 1: 节点编号 1 ~ n 
        """
        _size = n + 1 if base == 1 else n
        self.parent = list(range(_size))
        self.rank = [0] * _size             # 秩, 按秩合并，控制树高

        self.block_size = [1] * _size       # 每个连通块的节点数量
        self.block_count = n                # 连通块数量

        self.dis = [0] * _size              # 相对距离/权重

    def find(self, x: int) -> int:
        """ 迭代路径压缩 + 距离更新"""
        path = []
        root = x

        parent = self.parent
        dis = self.dis

        while parent[root] != root:
            path.append(root)
            root = parent[root]
        
        for node in reversed(path):
            dis[node] += dis[parent[node]]
            parent[node] = root

        return root

    def union(self, x: int, y: int) -> bool:
        """ 按秩合并 """
        return self.merge(x, y, 0)
    
    def merge(self, _from: int, _to: int, value: int = 0) -> bool:
        """ 有向合并 """
        x, y = self.find(_from), self.find(_to)
        if x == y:
            return self.dis[_from] - self.dis[_to] == value
        
        if self.rank[x] < self.rank[y]:
            self.parent[x] = y
            self.dis[x] = value + self.dis[_to] - self.dis[_from]
            self.block_size[y] += self.block_size[x]
        else:
            self.parent[y] = x
            self.dis[y] = self.dis[_from] - self.dis[_to] - value
            self.block_size[x] += self.block_size[y]
            if self.rank[x] == self.rank[y]:
                self.rank[x] += 1

        self.block_count -= 1
        return True

    def is_connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)
    
    def get_relative_dis(self, _from: int, _to: int) -> int:
        if not self.is_connected(_from, _to):
            raise ValueError(f"节点 {_from} 和 {_to} 不连通，无法计算相对距离")
        # self.find(_from)
        # self.find(_to)
        return self.dis[_from] - self.dis[_to]

    def get_block_size(self, x: int) -> int:
        """返回 x 所在连通块的节点数"""
        return self.block_size[self.find(x)]
    
    def get_block_count(self) -> int:
        """返回当前连通块总数"""
        return self.block_count



class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        uf = UnionFind(n)

        for i in range(1, n):
            x = nums[i - 1]
            y = nums[i]
            if y - x <= maxDiff:
                uf.union(i, i - 1)

        ans = []
        for x, y in queries:
            if uf.is_connected(x, y):
                ans.append(True)
            else:
                ans.append(False)

        return ans



class Solution:
    # 灵神
    # 间断点 + 二分
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        idx = [i for i, (x, y) in enumerate(pairwise(nums)) if y - x > maxDiff]
        return [bisect_left(idx, u) == bisect_left(idx, v) for u, v in queries]
