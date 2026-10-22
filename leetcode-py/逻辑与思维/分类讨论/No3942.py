from typing import List


# 只有一个跳点的列表，例如[3, 4, 5, 0, 1, 2], [2, 1, 0, 5, 4, 3], 才可以被还原
# 只能溯源两种情况 要么是递增的[range(n)]，要么是递减的[range(n)]
# 准确说是 当前列表 如果能由 递增的[range(n)] 或 递减的[range(n)] 得到才有答案
# 根据跳点的位置情况又可以分成两种情况，两种情况取最小值即可

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        start = nums.index(0)

        inc = dec = True
        for i in range(n):
            x = nums[(start + i) % n]

            if x != i:
                inc = False
            if x != (n - i) % n:
                dec = False

            if not inc and not dec:
                return -1


        return min(start, n - start + 2) if inc else min(start + 1 + 1, n - start)



        