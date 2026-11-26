class Solution:
    def canAliceWin(self, n: int) -> bool:
        i = 10
        while n >= i:
            n -= i
            i -= 1
        return (10 - i) % 2 > 0