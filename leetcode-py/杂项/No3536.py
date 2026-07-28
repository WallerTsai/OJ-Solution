class Solution:
    def maxProduct(self, n: int) -> int:
        mx = mx2 = 0
        while n > 0:
            n, d = divmod(n, 10)
            if d > mx:
                mx2 = mx
                mx = d
            elif d > mx2:
                mx2 = d
        return mx * mx2