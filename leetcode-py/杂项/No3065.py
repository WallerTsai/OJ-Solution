from typing import List

class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        res = 0
        for num in nums:
            if num < k:
                res += 1
        return res
    
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        return sum(num < k for num in nums)