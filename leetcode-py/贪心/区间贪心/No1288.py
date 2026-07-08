from typing import List

class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x : (x[0], -x[1]))
        ans = right = 0
        for _, r in intervals:
            if r > right:
                right = r
                ans += 1
        return ans


