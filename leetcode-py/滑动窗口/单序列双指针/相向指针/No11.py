from typing import List

# class Solution:
#     def maxArea(self, height: List[int]) -> int:
#         #O(n**2),判断太多,太慢了
#         i,maxnum,lenth = 0,0,len(height)
#         if lenth <= 1:
#             return 0
#         while i <= lenth-2:
#             j = i+1
#             while j <= lenth-1:
#                 high = min(height[i],height[j])
#                 width = j-i
#                 if maxnum < (high * width):
#                     maxnum = high * width
#                 j += 1
#             i += 1
#         return maxnum

class Solution:
    def maxArea(self, height: List[int]) -> int:
        """在两边设置两指针,短一边动,长的不动,动的过程中底宽会
缩短,两指针碰到更短的直接跳过,碰到长的计算对比"""
        i, j,max_num = 0,len(height)-1,0
        temt = 0
        while i < j :
            if height[i] < height[j]:
                if height[i] > temt:
                    max_num = max(max_num, height[i] * (j - i))
                    temt = height[i]
                i += 1
            else:
                if height[j] > temt:
                    max_num = max(max_num, height[j] * (j - i))
                    temt = height[j]
                j -= 1
        return max_num


if __name__ == "__main__":
    height = [1,8,6,2,5,4,8,3,7]
    fun = Solution()
    outcome = fun.maxArea(height)
    print(outcome)