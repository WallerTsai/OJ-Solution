from typing import List
import bisect
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        length = len(nums)
        left = 0
        right = length-1

        if length == 1: #只有一个元素
            if nums[0] == target:
                return 0
            else:
                return -1
            
        if nums[left]<nums[right]:  #列表是有序的
            index = bisect.bisect_left(nums,target)
            if index < length and nums[index]==target:
                return index
            else:
                return -1
        

        while nums[left]>nums[right]:   #列表旋转后
            if nums[left] > target > nums[right]:
                return -1
            elif nums[left] < target:
                left += 1
            elif nums[right] > target:
                right -= 1
            else:
                if nums[left] == target:
                    return left
                if nums[right] == target:
                    return right
        else:
                return -1 



class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) >> 1
            x = nums[mid]
            if target > nums[-1] >= x:
                right = mid
            elif x > nums[-1] >= target:
                left = mid + 1
            elif x >= target:
                right = mid
            else:
                left = mid + 1
        # print(left, right)
        return left if nums[left] == target else -1





