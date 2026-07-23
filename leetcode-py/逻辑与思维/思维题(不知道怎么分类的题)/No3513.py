from typing import List


class Solution:
    # 排列；可相等
    # 理论上能得[0 , 2 ^ n - 1] 
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        return 1 << len(nums).bit_length() if len(nums) > 2 else len(nums)




        