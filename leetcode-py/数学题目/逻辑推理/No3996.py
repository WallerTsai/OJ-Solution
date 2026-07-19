class Solution:
    def canReach(self, start: list[int], target: list[int]) -> bool:
        return (sum(start) + sum(target)) % 2 == 0