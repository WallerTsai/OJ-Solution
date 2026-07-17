from bisect import bisect_right
from itertools import accumulate
from math import comb
from typing import List


class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        # 转换值域
        MX = max(nums)
        cnt = [0] * (MX + 1)
        for num in nums:
            cnt[num] += 1

        # 前缀（倍率）
        for i in range(1, MX + 1):
            for p in range(2 * i, MX + 1, i):
                cnt[i] += cnt[p]

        # C(2, n)
        for i, x in enumerate(cnt):
            cnt[i] = comb(x, 2)

        # 容斥
        for i in range(MX, 0, -1):
            for j in range(i * 2, MX + 1, i):
                cnt[i] -= cnt[j]

        # 前缀
        pre = list(accumulate(cnt))

        # 二分查找
        res = []
        for q in queries:
            idx = bisect_right(pre, q)
            res.append(idx)

        return res




