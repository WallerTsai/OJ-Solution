from typing import List
class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # 倒着来
        aset = set()
        for i in range(len(nums)-1,-1,-1):
            if nums[i] in aset:
                return i // 3 + 1
            aset.add(nums[i])
        return 0    #3ms

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        if len(nums) == len(set(nums)):
            return 0
        # 倒着来
        aset = set()
        for i in range(len(nums)-1,-1,-1):
            if nums[i] in aset:
                return i // 3 + 1
            aset.add(nums[i])
        return 0    # 0ms
