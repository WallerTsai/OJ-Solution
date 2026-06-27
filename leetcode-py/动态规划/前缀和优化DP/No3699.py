import numpy as np
from itertools import accumulate


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        pass



class Solution:
    # 灵神
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 1_000_000_007
        k = r - l + 1

        f0 = [1] * k  # 后两个数递增
        f1 = [1] * k  # 后两个数递减
        for _ in range(n - 1):
            s0 = list(accumulate(f0, initial=0))
            s1 = list(accumulate(f1, initial=0))
            for j in range(k):
                f0[j] = s1[j] % MOD
                f1[j] = (s0[k] - s0[j + 1]) % MOD

        return (sum(f0) + sum(f1)) % MOD



class Solution:
    # S神
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        mod = 1000000007
        
        # 边界特判：长度为 1 时，直接返回区间内的元素个数
        if n == 1:
            return r - l + 1
        
        # 状态数组：长度精确为 r - l，代表单调关系中候选元素的个数
        dp = np.ones(r - l, dtype=np.int64)
        
        for _ in range(n - 1):
            # 翻转数组切换升降状态，求前缀和完成状态转移并取模
            dp = np.cumsum(dp[::-1]) % mod
            
        # 结果乘以 2（涵盖了“升降升”和“降升降”两种对称分布）
        return int(2 * dp.sum() % mod)






