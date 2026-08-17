from functools import cache
from itertools import accumulate
from math import inf
from typing import List


# 定义：dp(i, j) 为在子数组 li[i, j) 上能获得的最大分数
# 子问题：枚举 i < k < j 
# dp(i, j) = max(dp(i, k) + sum(li[i, k), dp(k, j) + sum(li[k, j))
# 目标：dp(0, n)
# 边界：dp(i, i + 1) = 0
class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        pre_sum = list(accumulate(stoneValue, initial=0))

        @cache
        def dfs(i: int, j: int) -> int:
            if j - i == 1:
                return 0

            res = 0
            for k in range(i + 1, j):
                sum_left, sum_right = pre_sum[k] - pre_sum[i], pre_sum[j] - pre_sum[k]

                choice = None
                if sum_left < sum_right:
                    choice = dfs(i, k) + sum_left
                elif sum_left > sum_right:
                    choice = dfs(k, j) + sum_right
                else:
                    choice = max(dfs(i, k) , dfs(k, j)) + sum_left

                res = max(res, choice)

            return res

        ans = dfs(0, len(stoneValue))
        dfs.cache_clear()

        return ans 



class Solution:
    # 灵神
    def stoneGameV(self, stoneValue: List[int]) -> int:
        n = len(stoneValue)
        s = list(accumulate(stoneValue, initial=0))  # stoneValue 的前缀和
        f = [[0] * (n + 1) for _ in range(n)]
        suf_max = [[-inf] * (n + 1) for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            suf_max[i][i + 1] = -s[i]  # f[i][i+1] - s[i] = 0 - s[i] = -s[i]
            pre_max = 0
            k = i + 1
            for j in range(i + 2, n + 1):
                while s[k] - s[i] <= s[j] - s[k]:
                    pre_max = max(pre_max, f[i][k] + s[k])
                    k += 1
                # 循环结束后 s[k] - s[i] > s[j] - s[k]
                q = k if s[k - 1] - s[i] != s[j] - s[k - 1] else k - 1
                f[i][j] = max(pre_max - s[i], suf_max[q][j] + s[j])
                suf_max[i][j] = max(suf_max[i + 1][j], f[i][j] - s[i])

        return f[0][n]

        