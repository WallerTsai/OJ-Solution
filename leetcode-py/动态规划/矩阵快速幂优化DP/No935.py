from functools import cache



class Solution:
    def knightDialer(self, n: int) -> int:
        MOD = 10 ** 9 + 7

        @cache
        def dfs(i: int, j: int):
            if i == 0:
                return 1
            
            res = None
            if j == 0:
                res = dfs(i - 1, 1) + dfs(i - 1, 2)
            elif j == 1:
                res = dfs(i - 1, 0) * 2
            elif j == 2:
                res = dfs(i - 1, 0) * 2 + dfs(i - 1, 3)
            elif j == 3:
                res = dfs(i - 1, 2) * 2

            return res % MOD
        
        if n == 1:
            return 10

        return (dfs(n - 1, 0) * 4 + dfs(n - 1, 1) * 2 +
                dfs(n - 1, 2) * 2 + dfs(n - 1, 3)) % MOD


import numpy as np

def pow_mul(mat: np.ndarray, exp: int, mod: int):
    res = np.eye(*mat.shape, dtype=np.int64)

    while exp:
        if exp & 1:
            res = res @ mat % mod
        mat = mat @ mat % mod
        exp >>= 1

    return res

class Solution:
    # 矩阵快速幂
    def knightDialer(self, n: int) -> int:
        MOD = 10 ** 9 + 7

        if n == 1:
            return 10
        
        m = np.array([
            [0, 1, 1, 0],
            [2, 0, 0, 0],
            [2, 0, 0, 1],
            [0, 0, 2, 0]
        ], dtype=np.int64)

        pow_m = pow_mul(m, n - 1, MOD)
        f0 = np.array([[1], [1], [1], [1]], dtype=np.int64)
        fn = pow_m @ f0 % MOD

        weights = np.array([[4], [2], [2], [1]], dtype=np.int64)

        return int(np.sum(fn * weights) % MOD)


class Solution:
    # 矩阵快速幂
    def knightDialer(self, n: int) -> int:
        MOD = 10 ** 9 + 7

        if n == 1:
            return 10
        
        m = np.array([
            [0, 1, 1, 0],
            [2, 0, 0, 0],
            [2, 0, 0, 1],
            [0, 0, 2, 0]
        ], dtype=np.int64)

        pow_m = pow_mul(m, n - 1, MOD)
        f0 = np.array([1, 1, 1, 1], dtype=np.int64)
        fn = pow_m @ f0 % MOD

        weights = np.array([4, 2, 2, 1], dtype=np.int64)

        return int(np.sum(fn * weights) % MOD)