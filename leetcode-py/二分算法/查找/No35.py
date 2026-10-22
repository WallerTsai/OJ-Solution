from typing import List
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        index = 0
        while len(nums)>1:
            mid = nums[len(nums)//2]
            if target >= mid:
                index += len(nums)//2
                nums = nums[len(nums)//2:]
            else:
                nums = nums[:len(nums)//2]

        if len(nums) == 1 and target > nums[0]:
            index +=1

        return index
