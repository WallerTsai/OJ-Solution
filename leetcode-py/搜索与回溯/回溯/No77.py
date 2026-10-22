from typing import List
import itertools
class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        path = [0] * k

        def dfs(i:int,times:int):

            for j in range(i,n+1):
                path[times-1] = j
                if times == k:
                    res.append(path.copy())     #这里不能漏了copy()
                else:
                    dfs(j+1,times+1)
            return
        
        dfs(1,1)
        return res
    
class Solution:
    # 优化
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        path = [0] * k

        # 如果此时n = 7,k = 4,那么当i = 5时候就没有意义了,
        # 选不满还浪费了时间,虽然不会报错
        def dfs(i:int,times:int):

            max_num = n-(k-1)+(times-1)
            for j in range(i,max_num+1):
                path[times-1] = j
                if times == k:
                    res.append(path.copy())     #这里不能漏了copy()
                else:
                    dfs(j+1,times+1)
            return
        
        dfs(1,1)
        return res
    
class Solution:
    # 再优化一下
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        path = [0] * k

        # 如果此时n = 7,k = 4,那么当i = 5时候就没有意义了,
        # 选不满还浪费了时间,虽然不会报错
        # 简单计算提出来不要重复计算
        max_num = n-(k-1)
        def dfs(i:int,times:int):

            for j in range(i,max_num+times):
                path[times-1] = j
                if times == k:
                    res.append(path.copy())     #这里不能漏了copy()
                else:
                    dfs(j+1,times+1)
            return

        dfs(1,1)
        return res

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        return list(itertools.combinations(range(1, n+1), k))

if __name__ == "__main__":
    n = 4
    k = 2
    fun = Solution()
    print(fun.combine(n,k))