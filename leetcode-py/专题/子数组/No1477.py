from collections import defaultdict
from math import inf
from typing import List

# 由 No560 的分析：这道题可以使用滑动窗口(我偏不)
# 维护前缀数组 + 哈希表

class Solution:
    def minSumOfLengths(self, arr: List[int], k: int) -> int:
        n = len(arr)
        pos = {0: -1}                     
        record = [inf] * n          
        ans = inf
        pre = 0

        for right, x in enumerate(arr):
            pre += x
            y = pre - k

            if y in pos:
                l1 = right - pos[y] 
                l2 = record[pos[y]] if pos[y] >= 0 else inf
                ans = min(ans, l1 + l2)
                record[right] = min(record[right - 1], l1) if right > 0 else l1
            else:
                record[right] = record[right - 1] if right > 0 else inf

            pos[pre] = right

        return -1 if ans == inf else ans
            
            






        