from collections import defaultdict
from typing import List


class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        seat1 = 0b11110
        seat2 = 0b1111000
        seat3 = 0b111100000

        cnt = defaultdict(int)
        for x, y in reservedSeats:
            cnt[x] |= 1 << (y - 1)

        ans = (n - len(cnt)) * 2 # 整行为空
        for i in cnt.values():
            if i & seat1 == 0 and i & seat3 == 0:
                ans += 2
            elif any(i & seat == 0 for seat in (seat1, seat2, seat3)):
                ans += 1

        return ans