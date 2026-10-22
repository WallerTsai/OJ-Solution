from typing import List

# class Solution:
#     def threeSumClosest(self, nums: List[int], target: int) -> int:
#         res = None
#         nums.sort()  # 先排序

#         n = len(nums)

#         if n < 3:
#             return res
#         if n == 3:
#             return sum(nums)
        
#         differ = abs(nums[0] + nums[1] + nums[2] - target)
#         for i in range(n):
#             # if nums[i] > target:
#             #     break  # 如果当前数字大于targer，直接退出
#             if i > 0 and nums[i] == nums[i - 1]:
#                 continue  # 去重
            
#             left, right = i + 1, n - 1
#             while left < right:
#                 total = nums[i] + nums[left] + nums[right]
#                 if total == target:
#                     return total
#                 if abs(total - target) < differ:
#                     differ = abs(total - target)
#                     res = total
#                     while left < right and nums[left] == nums[left + 1]:
#                         left += 1  # 去重
#                     # while left < right and nums[right] == nums[right - 1]:
#                     #     right -= 1  # 去重
#                     left += 1
#                     # right -= 1
#                 else:
#                     while left < right and nums[right] == nums[right - 1]:
#                         right -= 1  # 去重
#                     right -= 1
        
#         return res if res is not None else (nums[0] + nums[1] + nums[2])
#          #    nums = [4,0,5,-5,3,3,0,-4,-5]出错无法解决

# class Solution:
#     def threeSumClosest(self, nums: List[int], target: int) -> int:
#         res = None
#         nums.sort()  # 先排序

#         n = len(nums)

#         if n < 3:
#             return res
#         if n == 3:
#             return sum(nums)
        
#         if nums[0] + nums[1] + nums[2] >= target:
#             return nums[0] + nums[1] + nums[2]
#         if nums[-1] + nums[-2] + nums[-3] <= target:
#             return nums[-1] + nums[-2] + nums[-3]

#         differ = abs(nums[0] + nums[1] + nums[2] - target)
#         for i in range(n):
#             if i > 0 and nums[i] == nums[i - 1]:
#                 continue  # 去重
#             j = i+1

#             while j < n-1:
#                 k = j+1

#                 while k < n:
#                     total = nums[i] + nums[j] + nums[k] 
#                     if total == target:
#                         return total
#                     else:
#                         if abs(total - target) < differ:
#                             differ = abs(total - target)
#                             res = total
#                         else:
#                             if nums[j]>=0 and total > target:
#                                 break
#                         while k < n-1 and nums[k+1] == nums[k]:
#                             k += 1
#                     k += 1
#                 j += 1
#         return res  if res is not None else (nums[0] + nums[1] + nums[2])
#         #太慢


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        lenth = len(nums)
        basevalue = nums[0] + nums[1] + nums[2]
        res = basevalue
        if lenth < 3:
            raise IndexError("index number is less than 3 ")
        if lenth == 3:
            return sum(nums)
        if basevalue >= target:
            return nums[0] + nums[1] + nums[2]
        if nums[-1] + nums[-2] + nums[-3] <= target:
            return nums[-1] + nums[-2] + nums[-3]
        
        differ = abs(target-basevalue)

        for i in range(lenth-2):
            a = nums[i]
            if i and a == nums[i-1]:
                continue

            temp_sum = a + nums[i+1] + nums[i+2]
            if temp_sum > target:
                if temp_sum - target < differ:
                    res = temp_sum
                break

            temp_sum = a + nums[-2] + nums[-1]
            if temp_sum < target:
                if target - temp_sum < differ:
                    differ = target - temp_sum
                    res = temp_sum
                continue


            j,k = i+1,lenth-1
            while j<k:
                temp_sum = a + nums[j] + nums[k]
                if temp_sum == target:
                    return temp_sum
                elif temp_sum > target:
                    if temp_sum - target < differ:
                        differ = temp_sum - target
                        res = temp_sum
                    while k-1>j and nums[k-1] == nums[k]:
                        k -= 1
                    k -= 1
                else:
                    if target-temp_sum < differ:
                        differ = target-temp_sum
                        res = temp_sum
                    while j+1 < k and nums[j+1]==nums[j]:
                        j += 1
                    j += 1
        return res






if __name__ == "__main__":
    fun = Solution()
    nums = [-1000,-5,-5,-5,-5,-5,-5,-1,-1,-1]
    outcome = fun.threeSumClosest(nums,-14)
    print(outcome)


