from math import inf
from typing import List


class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        ans = -inf
        pre_min,pre_max = inf,-inf
        for array in arrays:
            ans = max(ans,pre_max-array[0],array[-1]-pre_min)
            pre_max = max(pre_max,array[-1])
            pre_min = min(pre_min,array[0])
        return ans # 79ms


