class Solution:
    def findNthDigit(self, n: int) -> int:
        length = 1
        count = 9
        while n > length * count:
            n -= length * count
            length += 1
            count *= 10

        start = pow(10, length -  1)
        num = start + (n - 1) // length
        idx = (n - 1) % length
        return int(str(num)[idx])