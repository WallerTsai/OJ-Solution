from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        length = len(nums)
        path = [0] * length

        def dfs(times:int,new_nums:List[int]):
            if times == length:
                if path not in res:
                    res.append(path.copy())
                return
            for i in new_nums:
                path[times] = i
                next_nums = new_nums[:]
                next_nums.remove(i)
                dfs(times+1,next_nums)

        dfs(0,nums)
        return res  # 587ms
    
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        path = []
        on_path = [False] * n 

        def dfs(i):
            if i == n:
                res.append(path[:])
                return 
            for j , k in enumerate(on_path):
                if k:
                    continue
                if j > 0 and nums[j] == nums[j-1] and not on_path[j-1]:
                    continue
                path.append(nums[j])
                on_path[j] = True
                dfs(i+1)
                on_path[j] = False
                path.pop()
        nums.sort()
        dfs(0)
        return res
    
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        def backtrack(path, used):
            # 当路径长度等于数组长度时，说明找到了一种排列
            if len(path) == len(nums):
                res.append(path[:])  # 保存当前排列
                return
            
            # 遍历所有数字，尝试将未使用的数字加入排列
            for i in range(len(nums)):
                if used[i]:  # 如果当前数字已经被使用，跳过
                    continue
                # 做选择
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:  # 如果当前数字和前一个数字相同，且前一个数字未被使用
                    continue
                used[i] = True
                path.append(nums[i])
                
                # 递归进入下一层
                backtrack(path, used)
                
                # 撤销选择
                path.pop()
                used[i] = False
        
        # 初始化变量
        res = []
        nums.sort()
        used = [False] * len(nums)  # 标记数组，表示数字是否被使用
        backtrack([], used)  # 初始路径为空，所有数字均未使用
        return res