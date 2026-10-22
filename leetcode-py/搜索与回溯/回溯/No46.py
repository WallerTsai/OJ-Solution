from typing import List
import time
from functools import cache

class Solution:
    
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        length = len(nums)
        path = [0] * length

        def dfs(times:int,new_nums:List[int]):
            if times == length:
                res.append(path.copy())
                return
            for i in new_nums:
                path[times] = i
                next_nums = new_nums[:]
                next_nums.remove(i)
                dfs(times+1,next_nums)

        dfs(0,nums)
        return res

test_nums = [1,2,3,4,5,6,7,8,9,0]
fun = Solution()
start_time = time.time()
outcome = fun.permute(test_nums)
end_time = time.time()
print("{:.20}".format(end_time-start_time))
