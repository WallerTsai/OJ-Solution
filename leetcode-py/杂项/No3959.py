class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        li = [int(ch) for ch in str(n)]

        digitSum = sum(li)
        squareSum = sum(pow(i, 2) for i in li)

        return squareSum - digitSum >= 50


class Solution:
    # 灵神
    def checkGoodInteger(self, n: int) -> bool:
        diff = 0
        while n > 0:
            d = n % 10
            diff += d * d - d
            n //= 10
        return diff >= 50