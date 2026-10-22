from typing import List


class Solution:
    def minimumRemoval(self, beans: List[int]) -> int:
        beans.sort()
        ans = s = sum(beans)
        n = len(beans)
        left_total  = 0
        for i, bean in enumerate(beans):
            right_exc = s - bean * (n - i)
            ans = min(ans, left_total + right_exc)
            left_total += bean
            s -= bean
        return ans  # 261ms


class Solution:
    def minimumRemoval(self, beans: List[int]) -> int:
        beans.sort()
        n = len(beans)
        max_save = max((n - i) * v for i, v in enumerate(beans))
        return sum(beans) - max_save    # 141ms
