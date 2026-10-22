from typing import List
import bisect
# class Solution:
#     def searchRange(self, nums: List[int], target: int) -> List[int]:

#         if not nums:
#             return [-1,-1]
        
#         left = bisect.bisect_left(nums,target)
#         if left>=len(nums):
#             return [-1,-1]
        
#         right = bisect.bisect_right(nums,target) -1 

#         if nums[left] != target or nums[right] != target :
#             return [-1,-1]
#         return [left,right]

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        def my_bisect(nums:List[int],target:int)->int:
            left,right = 0,len(nums)
            while left < right:
                mid = (left+right) // 2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left     #存在着返回第一个值的下标,不存在则返回刚好比它大的值的下标

        left = my_bisect(nums,target)

        if left == len(nums) or nums[left] != target:   #1:nums为空 2:target不存在
            return [-1,-1]

        right = my_bisect(nums,target+1) -1

        return [left,right]

if __name__ == "__main__":
    fun = Solution()
    nums = [5,7,7,8,8,10]
    outcome = fun.searchRange(nums,8)
    print(outcome)
