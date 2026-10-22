from bisect import bisect_left
from collections import deque
from itertools import pairwise
from typing import List


class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        position.sort()
        q = deque()

        q.append((position[0],position[-1]))
        m -= 2

        while m:
            l,r = q.popleft()
            mid = (l+r)//2
            index = bisect_left(position,mid)
            if position[index] == r and position[index-1] == l:
                continue
    # 此路不通

class Solution:
    # 本质上是二分查找
    def maxDistance(self, position: List[int], m: int) -> int:
        position.sort()

        if m == 2:
            return position[-1] - position[0]
        
        def check(x:int):
            count = 1
            pre = position[0]
            for pos in position[1:]:
                if pos - pre >= x:
                    count += 1
                    pre = pos
            return count >= m
        
        left,right = 1,(position[-1] - position[0])//(m-1)
        while left < right:
            mid = (left + right + 1) // 2
            if check(mid):
                left = mid
            else:
                right = mid - 1
        
        return left # 207ms

class Solution:
    def maxDistance(self, position: List[int], m: int) -> int:
        def check(d: int) -> bool:
            d += 1
            cnt = 1
            pre = position[0]
            for p in position:
                if p >= pre + d:
                    cnt += 1
                    pre = p
            return cnt < m

        position.sort()
        right = (position[-1] - position[0]) // (m - 1)
        return bisect_left(range(right), True, key=check) # 182ms
