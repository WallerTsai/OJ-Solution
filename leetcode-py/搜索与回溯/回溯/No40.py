from typing import List

# class Solution:
#     def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
#         res = []
#         path = []
#         length = len(candidates)
#         candidates.sort()
#         def dfs(start_index:int,the_target:int):
#             if the_target == 0:
#                 res.append(path.copy())
#                 return
#             if the_target <0:
#                 return
#             temp = None
#             for i in range(start_index,length):
#                 if candidates[i] == temp:
#                     continue
#                 else:
#                     temp = candidates[i]
#                 if the_target >= candidates[i]:
#                     path.append(candidates[i])
#                     dfs(i+1,the_target - candidates[i])
#                     path.pop()
                    

#         dfs(0,target)
#         return res

from collections import Counter
# class Solution:
#     def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
#         counter = Counter(candidates)
#         res = []
#         path = [0]
#         def dfs(dict:dict,the_target):
#             flat = False
#             if the_target == 0:
#                 res.append(path[:])
#                 return True
#             if the_target < 0:
#                 return  False
#             for num,count in list(dict.items()):
#                 if num <= the_target and count != 0:
#                     path.append(num)
#                     dict[num] -= 1
#                     flat = dfs(dict.copy(),the_target-num)
#                     if not flat:
#                         dict[num] += 1
#                     path.pop()
#                 dict.pop(num)
#             return flat
#         key_list = list(counter.keys())
#         for key in key_list:
#             if key > target:
#                 counter.pop(key)
#                 continue
#             counter[key] -= 1
#             path[0] = key
#             dfs(counter.copy(),target-key)
#             counter.pop(key)
#         return res
    
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        counter = Counter(candidates)
        res = []
        path = []
        def dfs(dict:dict,the_target):
            if the_target == 0:
                res.append(path[:])
                return 
            if the_target < 0:
                return 
            for num,count in list(dict.items()):
                if num <= the_target and count != 0:
                    path.append(num)
                    dict[num] -= 1
                    dfs(dict.copy(),the_target-num)
                    path.pop()
                dict.pop(num)
        dfs(counter.copy(),target)
        return res



# 2024/01/26
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        length = len(candidates)
        res = []
        path = []

        def dfs(i:int,cur_sum:int) -> None:
            if cur_sum == 0:
                res.append(path.copy())
                return
            if i == length:
                return
            
            x =  candidates[i]
            if x > cur_sum:
                return
            
            path.append(x)  # 选
            dfs(i+1,cur_sum-x)

            path.pop() # 恢复现场

            # 不选当前的x
            # 跳到下一个和x不同的处
            i += 1
            while i < length and candidates[i] == x:
                i += 1
            dfs(i,cur_sum)

        dfs(0,target)
        return res

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        length = len(candidates)
        res = []
        path = []

        def dfs(i:int,cur_sum) -> None:
            if cur_sum == 0:
                res.append(path.copy())
                return
            
            for j in range(i,length):
                if candidates[j] > cur_sum: # 剪枝
                    break
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                path.append(candidates[j])
                dfs(j+1,cur_sum=cur_sum-candidates[j])
                path.pop()
            
        dfs(0,target)
        
        return res


fun = Solution()
candidates = [10,1,2,7,6,1,5]
outcome = fun.combinationSum2(candidates,8)
print(outcome)