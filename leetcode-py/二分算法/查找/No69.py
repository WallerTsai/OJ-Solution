class Solution:
    def mySqrt(self, x: int) -> int:
        if x ==1:
            return 1
        left = 0
        right = x
        while left+1 < right:
            mid = (right+left)//2
            if mid**2 <= x:
                left = mid
            else:
                right = mid
            
        return left