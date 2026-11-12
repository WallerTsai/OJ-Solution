from typing import List


class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        i = 0
        while i < n - 1:
            if nums[i] ==nums[i + 1]:
                i += 1
                continue

            j = i
            is_inc = nums[i] < nums[i + 1]
            i += 2
            while i < n and nums[i - 1] != nums[i] and (nums[i - 1] < nums[i]) == is_inc:
                i += 1

            ans = max(ans, i - j)
            i -= 1

        return ans


        