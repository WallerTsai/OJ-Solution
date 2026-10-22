from functools import cache


class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        cnt = [0] * 46
        for i in range(lowLimit,highLimit+1):
            count = 0
            while i:
                count += i % 10
                i //= 10
            cnt[count] += 1
        return max(cnt) # 159ms
    
class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        @cache
        def dfs(x:int):
            if x <= 0:
                return 0
            return x % 10 + dfs(x//10)
        
        cnt = [0] * 46
        for i in range(lowLimit,highLimit+1):
            count = dfs(i)
            cnt[count] += 1
        return max(cnt)