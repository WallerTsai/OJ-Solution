from typing import List


class Solution:
    # ∑(k_i −1)=(∑k_i)−cycles=n−cycles
    def minSwaps(self, nums: List[int]) -> int:
        idx_map = {x: i for i, x in enumerate(nums)}
        li = sorted(nums, key=lambda x: ( sum(map(int, str(x))), x ) )

        cnt = 0
        visited = set()
        for x in li:
            if x not in visited:
                cnt += 1
                idx = idx_map[x]
                while li[idx] not in visited:
                    visited.add(li[idx])
                    idx = idx_map[li[idx]]

        return len(nums) - cnt



class Solution:
    # 这个解法牛逼
    def minSwaps(self, nums: List[int]) -> int:
        n = len(nums)

        order = sorted(
            range(n),
            key=lambda i: (sum(map(int, str(nums[i]))), nums[i])
        )

        ans = 0
        for i in range(n):
            while order[i] != i:
                j = order[i]
                order[i], order[j] = order[j], order[i]
                ans += 1

        return ans


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))    # 有时候是 n - 1
        self.count = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def is_same(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)
    
    def merge(self, _from: int, _to: int) -> bool:
        x, y = self.find(_from), self.find(_to)
        if x == y:
            return False
        self.parent[x] = y
        self.count -= 1
        return True

    
class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        n = len(nums)
        uf = UnionFind(n)

        order = sorted(
            range(n),
            key=lambda i: (sum(map(int, str(nums[i]))), nums[i])
        )

        for i, x in enumerate(order):
            uf.merge(i, x)

        return n - uf.count



        