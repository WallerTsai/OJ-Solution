from typing import List
class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        path = [0] * k

        def dfs(num:int,times:int,target:int):

            if times == k+1:
                if target == 0:
                    res.append(path.copy())
                else:
                    return
            else:
                if target<=0:
                    return
                for i in range(num,10-k+times):
                    path[times-1] = i
                    dfs(i+1,times+1,target-i)

        dfs(1,1,n)
        return res