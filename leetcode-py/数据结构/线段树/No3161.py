from typing import List
from sortedcontainers import SortedList # type: ignore

class SegmentTree:
    __slots__ = ('op', 'e', 'n', 'height', 'size', 'tree')

    def __init__(self, op, e, v):
        self.op = op
        self.e = e

        if isinstance(v, int):
            v = [e] * v
        
        self.n = len(v)
        self.height = (self.n - 1).bit_length()
        self.size = 1 << self.height
        
        self.tree = [e] * (2 * self.size)
        
        tree = self.tree
        size = self.size
        for i in range(self.n):
            tree[size + i] = v[i]
        
        for i in range(size - 1, 0, -1):
            self._pushup(i)

    def _pushup(self, k):
        self.tree[k] = self.op(self.tree[2 * k], self.tree[2 * k + 1])

    def set(self, p, x):
        p += self.size
        self.tree[p] = x
        for i in range(1, self.height + 1):
            self._pushup(p >> i)

    def get(self, p):
        return self.tree[p + self.size]

    def query(self, left, right):
        if left == right:
            return self.e
        left += self.size
        right += self.size
        sml = self.e
        smr = self.e
        op = self.op
        tree = self.tree
        
        while left < right:
            if left & 1:
                sml = op(sml, tree[left])
                left += 1
            if right & 1:
                right -= 1
                smr = op(tree[right], smr)
            left >>= 1
            right >>= 1
        return op(sml, smr)

    def all(self):
        return self.tree[1]

    def max_right(self, left, g):
        if left == self.n: return self.n
        left += self.size
        sm = self.e
        first = True
        tree = self.tree
        op = self.op
        size = self.size
        while first or (left & -left) != left:
            first = False
            while left % 2 == 0:
                left >>= 1
            if not g(op(sm, tree[left])):
                while left < size:
                    left *= 2
                    if g(op(sm, tree[left])):
                        sm = op(sm, tree[left])
                        left += 1
                return left - size
            sm = op(sm, tree[left])
            left += 1
        return self.n

    def min_left(self, right, g):
        if right == 0: return 0
        right += self.size
        sm = self.e
        first = True
        tree = self.tree
        op = self.op
        size = self.size
        while first or (right & -right) != right:
            first = False
            right -= 1
            while right > 1 and (right % 2):
                right >>= 1
            if not g(op(tree[right], sm)):
                while right < size:
                    right = 2 * right + 1
                    if g(op(tree[right], sm)):
                        sm = op(tree[right], sm)
                        right -= 1
                return right + 1 - size
            sm = op(tree[right], sm)
        return 0


class Solution:
    def getResults(self, queries: List[List[int]]) -> List[bool]:
        max_x = max(q[1] for q in queries)

        tree = SegmentTree(max, 0, max_x + 1)
        sl = SortedList([0])
        
        ans = []
        for q in queries:
            if q[0] == 1:
                x = q[1]
                pos = sl.bisect_left(x)
                pre = sl[pos - 1]
                tree.set(x, x - pre)
                
                if pos < len(sl):
                    nxt = sl[pos]
                    tree.set(nxt, nxt - x)
                
                sl.add(x)
                
            else:
                x, sz = q[1], q[2]
                
                pos = sl.bisect_right(x)
                pre = sl[pos - 1]
                max_d = tree.query(0, pre + 1)
                current_d = x - pre
                ans.append(max(max_d, current_d) >= sz)
                
        return ans