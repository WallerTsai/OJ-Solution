class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        ans = 0
        ban = set()
        i = 1
        while n:
            if i < (k+1)//2:
                ban.add(k-i)
            if i not in ban:
                ans += i
                n -= 1
            i += 1
        return ans

class Solution:
    # 数学
    def minimumSum(self, n: int, k: int) -> int:
        m = min(k // 2, n)
        return (m * (m + 1) + (k * 2 + n - m - 1) * (n - m)) // 2