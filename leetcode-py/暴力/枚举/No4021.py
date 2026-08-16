from math import inf


class Solution:
    def minOperations(self, s: str) -> int:
        def func(x: str, y: str) -> int:
            num = abs(ord(x) - ord(y))
            return min(num, 26 - num)

        def count(s: str) -> int:
            res = 0
            n = len(s)
            for i in range(n // 2):
                res += func(s[i], s[n - 1 - i])
            return res

        # n = len(s)
        visited = set()
        ans = inf
        shift = 0
        while s not in visited:
            visited.add(s)
            ans = min(ans, count(s) + shift)
            s = s[1:] + s[0]
            shift += 1

        return ans
