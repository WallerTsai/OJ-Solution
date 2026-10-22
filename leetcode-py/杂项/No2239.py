from math import inf
from typing import List
from bisect import bisect_left

class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        nums.sort()
        index = bisect_left(nums,0)

        if index != 0:
            num1 = nums[index-1]
        else:
            return nums[0]
        if index != len(nums):
            num2 = nums[index]
        else:
            return nums[-1]
        
        if -num1 >= num2:
            return num2
        else:
            return num1
        
class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        min_num = inf
        for num in nums:
            if num < 0:
                num = -num
            if num < min_num:
                min_num = num
        return min_num  # 错误
    
class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        min_num = nums[0]
        for num in nums:
            if num < 0 and abs(min_num) > -num:
                min_num = num
            elif num >= 0 and abs(min_num) >= num:
                min_num = num
        return min_num
    
class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        min_num = nums[0]
        for num in nums:
            if abs(num) < abs(min_num):
                min_num = num
            elif abs(num) == abs(min_num):
                if min_num < 0:
                    min_num = num
        return min_num