from math import inf
from typing import List


class Solution:
    def maxRatings(self, units: List[List[int]]) -> int:
        min1 = inf

        res = []
        for i, li in enumerate(units):
            li.sort()
            m1 = li[0]
            m2 = li[1] if len(li) > 1 else m1
            res.append(m2)
            min1 = min(min1, m1)

        res.sort()
        res[0] = min1

        return sum(res)