from typing import List

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.mul = [1.0] * n

    def find(self, x: int) -> int:
        p = self.parent
        if p[x] != x:
            root = self.find(p[x])
            self.mul[x] *= self.mul[p[x]]
            p[x] = root
        return p[x]

    def is_same(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def merge(self, _from: int, _to: int, value: float) -> None:
        x, y = self.find(_from), self.find(_to)
        if x == y:
            return
        # x ? from = mul[from], y ? to = mul[to], 
        # from -> to
        # => x -> y
        #    x --------> y
        #    ^          ^
        #   /           /
        # from -------> to

        # y ? x = (y ? to) ! (to ? from) ? (x ? from) = mul[to] ! value ? mul[from] 
        self.mul[x] = self.mul[_to] * value / self.mul[_from]
        self.parent[x] = y

    def query(self, _from: int, _to: int) -> float:
        if not self.is_same(_from, _to):
            return -1.0
        return self.mul[_from] / self.mul[_to]

    
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        id = dict()
        for a, b in equations:
            if a not in id:
                id[a] = len(id)
            if b not in id:
                id[b] = len(id)


        uf = UnionFind(len(id))
        for (a, b), v in zip(equations, values):
            uf.merge(id[a], id[b], v)

        ans = []
        for a, b in queries:
            if a not in id or b not in id:
                ans.append(-1.0)
            else:
                ans.append(uf.query(id[a], id[b]))

        return ans