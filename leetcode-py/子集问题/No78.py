from typing import List
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        length = len(nums)

        def backtrack(i:int)->None:
            if i == length:
                res.append(path.copy())
                return
            
            #不选
            backtrack(i+1)

            #选
            path.append(nums[i])
            backtrack(i+1)
            path.pop()      # 清理现场

        backtrack(0)
        return res

