from math import ceil


class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        MOD = 10 ** 9 + 7
        ans = 0
        cur = k
        for x in nums:
            if cur >= x:
                cur -= x
            else:
                diff = x - cur
                time = ceil(diff / k)
                ans += time
                cur = cur + k * time - x
        
        return ((ans + 1) * ans // 2) % MOD
    
class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        MOD = 1_000_000_007
        s = (sum(nums) - 1) // k
        return s * (s + 1) // 2 % MOD