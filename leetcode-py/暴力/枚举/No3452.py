from typing import List


class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        ans = 0
        length = len(nums)
        for i in range(length):
            l = max(i-k,-1)
            r = min(i+k,length)
            if (l == -1 or nums[i] > nums[l]) and (r == length or nums[i] > nums[r]):
                ans += nums[i]
        return ans

