from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        length = len(nums)
        left,right = 0,length - 1
        while left <= right:
            mid = (right + left) // 2
            if nums[mid] > nums[right]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] < nums[left]:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            
        if nums[left] == target:
            return True
        else:
            return False    # 错误

class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        length = len(nums)
        left,right = 0,length - 1
        while left <= right:
            mid = (right + left) // 2
            if nums[mid] == target:
                return True
            if nums[left] <= nums[mid] <= nums[right]:  # 有序
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:   # 无序
                if nums[mid] >= nums[left]:
                    if nums[left] <= target < nums[mid]:
                        right = mid - 1
                    else:
                        left = mid + 1
                else:
                    if nums[mid] < target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid - 1
        
        return False      
        # [1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,1,1]] 这个情况跑不了

class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        length = len(nums)
        left,right = 0,length - 1
        while left <= right:
            mid = (right + left) // 2
            if nums[mid] == target:
                return True
            # 这种情况会导致判断失效
            if nums[left] == nums[mid] == nums[right]:
                left += 1
                right -= 1
            elif nums[left] <= nums[mid] <= nums[right]:  # 有序
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:   # 无序
                if nums[mid] >= nums[left]:
                    if nums[left] <= target < nums[mid]:
                        right = mid - 1
                    else:
                        left = mid + 1
                else:
                    if nums[mid] < target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid - 1
        
        return False 

class Solution:
    # leetcode 参考
    def search(self, nums: List[int], target: int) -> bool:
        if not nums:
            return False

        low, high = 0, len(nums) - 1

        while low <= high:
            mid = low + (high - low) // 2
            # 如果找到，返回结果
            if nums[mid] == target:
                return True
            # 相当于去重
            if nums[low] == nums[mid] == nums[high]:
                low += 1
                high -= 1
            # 如果左区间有序
            elif nums[low] <= nums[mid]:
                # target 在左区间
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                # target 在右区间
                else:
                    low = mid + 1
            # 如果右区间有序
            else:
                # target 在右区间
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                # target 在左区间
                else:
                    high = mid - 1

        return False