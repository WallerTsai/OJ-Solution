from collections import Counter
from typing import List


class Solution:
    def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        li = [0]

        for ch in s:
            li.append(li[-1] ^ (1 << (ord(ch) - ord("a"))))

        res = []
        for l, r, k in queries:
            cnt = li[r + 1] ^ li[l]
            m = cnt.bit_count()

            res.append(m // 2 <= k)

        return res




