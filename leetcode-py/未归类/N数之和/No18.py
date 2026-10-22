from typing import List

class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        length,res= len(nums),[]
        for a in range(length-3): #枚举第一个数
            x = nums[a]     #存值

            #优化
            if a>0 and x == nums[a-1]:  #跳过重复数字
                continue
            if x + nums[a+1] + nums[a+1] + nums[a+2] > target:  #最小四个数和大于目标值则跳出
                break
            if x + nums[-1] + nums[-2] + nums[-3] < target:     #当前值与最大三个数之和小于目标值则跳过
                continue

            for b in range(a+1,length-2):   #枚举第二个数
                y = nums[b]

                #优化(同上)
                if b>a+1 and y == nums[b-1]:
                    continue
                if x + y + nums[b+1] + nums[b+2] > target:
                    break
                if x + y + nums[-1] + nums [-2] < target:
                    continue

                c,d = b+1,length-1      #第三和第四个数字
                while c<d:
                    j,k = nums[c],nums[d]
                    total = x+y+j+k

                    if total == target:
                        res.append([x,y,j,k])
                        c +=1
                        d -=1
                        #优化:跳过重复数字
                        while c<d and nums[c] == j:
                            c +=1
                        while c<d and nums[d] == k:
                            d -=1

                    elif total<target:
                        c +=1
                        while c<d and nums[c] == j:
                            c +=1
                    else: # total > target
                        d -=1
                        while c<d and nums[d] == k:
                            d -=1
        
        return res

