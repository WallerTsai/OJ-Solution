from typing import List
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        length = len(nums)

        left,right=0,length-1

        while left < right:
            mid = (left+right)//2
            if nums[mid] > nums[mid+1]:
                right = mid
            else:
                left = mid+1

        return right
