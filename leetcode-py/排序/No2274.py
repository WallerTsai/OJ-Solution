from itertools import pairwise
from typing import List
from bisect import bisect_left, bisect_right

class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: List[int]) -> int:
        special.sort()

        left = bisect_left(special,bottom)
        right = bisect_right(special,top)

        res = 0
        temp = bottom
        for i in range(left,right):
            res = max(res,special[i]-temp)
            temp = special[i]+1
        # 处理尾巴
        res = max(top-special[right-1],res)
        return res

class Solution:
# 作者：灵茶山艾府
    def maxConsecutive(self, bottom: int, top: int, special: List[int]) -> int:
        special.sort()
        ans = max(special[0] - bottom, top - special[-1])
        for x, y in pairwise(special):
            # pairwise用法
            # numbers = [1, 2, 3, 4]
            # pairs = list(pairwise(numbers))
            # print(pairs)  # 输出: [(1, 2), (2, 3), (3, 4)]
            ans = max(ans, y - x - 1)
        return ans

class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: List[int]) -> int:
        special.sort()

        left = bisect_left(special,bottom)
        right = bisect_right(special,top)

        res =  max(special[0] - bottom, top - special[-1])
        temp = special[left]+1
        for i in range(left+1,right):
            res = max(res,special[i]-temp)
            temp = special[i]+1

        return res

