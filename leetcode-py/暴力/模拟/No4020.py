from itertools import pairwise


class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:

        return sum(abs(x - y) for x, y in pairwise(requests)) + requests[0]