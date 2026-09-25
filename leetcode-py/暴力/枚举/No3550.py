from typing import List


class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i, x in enumerate(nums[: 28]):
            if sum(map(int, str(x))) == i:
                return i
        return -1