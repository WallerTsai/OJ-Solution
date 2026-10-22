from functools import cache
from itertools import pairwise
import math


class Solution:
    def hasSameDigits(self, s: str) -> bool:
        nums = list(map(int,s))
        while len(nums) != 2:
            temp = []
            for a,b in pairwise(nums):
                temp.append((a+b) % 10)
            nums = temp
        return nums[0] == nums[-1] # 超时
    
class Solution:
    def hasSameDigits(self, s: str) -> bool:
        nums = list(map(int,s))
        for i in range(len(nums),2,-1):
            for j in range(1,i):
                nums[j-1] = (nums[j-1] + nums[j]) % 10
        return nums[0] == nums[1] # 超时



            
@cache
def combination(n, k):
    return math.comb(n, k)
cb = [[0] * (k + 1) for k in range(100001)] 
for n in range(100001):
    for k in range(n + 1): 
        cb[n][k] = combination(n, k)
class Solution:
    def hasSameDigits(self, s: str) -> bool:
        a = b = 0
        nums = list(map(int,s))
        n = len(nums) - 2
        for i,num in enumerate(nums[:-1]):
            a += (num * combination(n,i)) % 10
        for i,num in enumerate(nums[1:]):
            b += (num * combination(n,i)) % 10
        return (a%10) == (b%10) # 爆内存