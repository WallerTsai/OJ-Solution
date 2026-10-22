from typing import List
# class Solution:
#     def nextPermutation(self, nums: List[int]) -> None:
#         """
#         Do not return anything, modify nums in-place instead.
#         """

#         cur_index = len(nums)-1
#         pre_index = cur_index-1

#         while nums[pre_index] >= nums[cur_index]:
#             cur_index -=1
#             pre_index = cur_index-1

#             if pre_index <0:
#                 nums.sort()
#                 return
            
#         nums[pre_index],nums[cur_index] = nums[cur_index],nums[pre_index]

#         return  #失败

# class Solution:
#     def nextPermutation(self, nums: List[int]) -> None:
#         """
#         Do not return anything, modify nums in-place instead.
#         """
#         length = len(nums)
#         if length <= 1:
#             return
#         cur_index = length-1
#         pre_index = cur_index-1

#         while nums[pre_index] >= nums[cur_index]:

#             pre_index -= 1

#             if pre_index <0:
#                 cur_index -= 1
#                 pre_index = cur_index-1

#             if cur_index == 0:
#                 nums[:] = nums[::-1]    #这里特别注意原地排序
#                 return
            
#         nums[pre_index],nums[cur_index] = nums[cur_index],nums[pre_index]
#         nums[pre_index+1:] = sorted(nums[pre_index+1:])

#         return  #给一个case狗到了

# class Solution:
#     def nextPermutation(self, nums: List[int]) -> None:
#         """
#         Do not return anything, modify nums in-place instead.
#         """
#         length = len(nums)
#         if length <= 1:
#             return

#         for i in range(2,length+1):

#             cur_index = length-1
#             pre_index = cur_index-1

#             while nums[pre_index] >= nums[cur_index]:

#                 pre_index -= 1

#                 if pre_index < length - i:
#                     cur_index -= 1
#                     pre_index = cur_index-1


#                 if cur_index == length - i:
#                     break
            
#             if cur_index != length - i:
#                 nums[pre_index],nums[cur_index] = nums[cur_index],nums[pre_index]
#                 nums[pre_index+1:] = sorted(nums[pre_index+1:])
#                 return  

#         nums[:] = nums[::-1]
#         return  #太慢 O(Nlogn)
    
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        length = len(nums)
        if length <= 1:
            return

        for i in range(2,length+1):
            cur_index = length - 1
            pre_index = length - i
            while nums[pre_index] >= nums[cur_index]:
                cur_index -= 1
                if cur_index == pre_index:
                    break

            if cur_index != pre_index:
                nums[pre_index],nums[cur_index] = nums[cur_index],nums[pre_index]
                nums[pre_index+1:] = sorted(nums[pre_index+1:])
                return 
            
        nums[:] = nums[::-1]
        return  #O(n)
# 最后还是题目不清晰,分析不够清楚,浪费大把时间

if __name__ == "__main__":
    fun = Solution()
    nums =[1,3,2]
    fun.nextPermutation(nums)
    print(nums)