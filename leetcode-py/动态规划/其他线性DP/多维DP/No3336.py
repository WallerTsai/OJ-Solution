from functools import cache
from typing import List
from math import gcd

class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        n = len(nums)
        MOD = 10 ** 9 + 7
        @cache
        def dfs(i: int, gcd1: int, gcd2: int):

            if i < 0:
                return 1 if gcd1 == gcd2 else 0

            res = 0
            # 不选
            res = (res + dfs(i - 1, gcd1, gcd2)) % MOD
            # 进第一个子序列
            res = (res + dfs(i - 1, gcd(gcd1, nums[i]), gcd2)) % MOD
            # 进第二个子序列
            res = (res + dfs(i - 1, gcd1, gcd(gcd2, nums[i]))) % MOD
            
            return res


        ans = dfs(n - 1, 0, 0) - 1
        dfs.cache_clear()

        return ans