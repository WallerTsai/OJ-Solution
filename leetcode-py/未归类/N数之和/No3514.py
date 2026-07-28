from itertools import combinations
from typing import List

class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        nums = set(nums)
        _set = {x ^ y for x in nums for y in nums}
        res = {x ^ y for x in nums for y in _set}
        return len(res)


class Solution:
    # 灵神
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        nums = list(set(nums))  # 优化：去重，减少循环次数
        st = {x ^ y for x, y in combinations(nums, 2)} | {0}
        return len({xy ^ z for xy in st for z in nums})