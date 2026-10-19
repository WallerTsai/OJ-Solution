from typing import List


class Solution:
    def targetIndices(self, nums: List[int], target: int) -> List[int]:
        cnt1 = cnt2 = 0
        for x in nums:
            if x < target:
                cnt1 += 1
            elif x == target:
                cnt2 += 1
        return list(range(cnt1, cnt1 + cnt2))