# 解法还是想到了：二分 + 容斥
# 没写好

from bisect import bisect_left
from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = lcm(a, b)
        lcm_ac = lcm(a, c)
        lcm_bc = lcm(b, c)
        lcm_abc = lcm(lcm_ab, c)

        def count(x: int) -> int:
            s_total = x // a + x // b + x // c
            s_ab = x // lcm_ab
            s_ac = x // lcm_ac
            s_bc = x // lcm_bc
            s_abc = x // lcm_abc
            return s_total - s_ab - s_ac - s_bc + s_abc

        def check(x: int) -> bool:
            return count(x) >= n

        right = n * min(a, b, c)
        return bisect_left(range(right), n, key = count)




