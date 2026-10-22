from typing import List
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        length = len(candidates)
        
        # start_index: 下一个开始的下标,可以使path按大小排序,避免重复
        def dfs(start_index:int,the_target:int):
            if the_target == 0:
                res.append(path.copy())         # 这里注意copy()
                return
            if the_target <0:
                return
            for i in range(start_index,length):
                if the_target >= candidates[i]:
                    path.append(candidates[i])
                    dfs(i,the_target - candidates[i])
                    path.pop()

        dfs(0,target)
        return res

if __name__ == "__main__":
    fun = Solution()
    candidates = [2,3,6,7]
    outcome = fun.combinationSum(candidates,7)
    print(outcome)