from math import inf
from typing import List


class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        ans = inf
        n = len(nums)
        for i in range(n - l + 1):
            cur = 0
            for j in range(i, min(i + r, n)):
                cur += nums[j]
                if cur > 0 and j - i + 1 >= l:
                    ans = min(ans, cur)

        return ans if ans != inf else -1


        