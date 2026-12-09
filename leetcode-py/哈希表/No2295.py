class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapping = dict()
        for u, v in reversed(operations):
            mapping[u] = mapping.get(v, v)

        for i, x in enumerate(nums):
            nums[i] = mapping.get(x, x)

        return nums

    





        