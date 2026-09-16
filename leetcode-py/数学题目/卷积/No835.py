# 数学分析
# img1: 下移 x 单位, 右移 y 单位
# f(x, y) = sum_{i=0}^{n-1} sum_{j=0}^{n-1} (img1[i][j] & img2[i + x][j + y])
# 其中 (-n + 1) <= x, y < n, 0 <= i, j < n

from collections import Counter
from typing import List


class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        n = len(img1)

        ans = 0
        for x in range(1 - n, n):
            for y in range(1 - n, n):
                count = 0
                
                for i in range(max(-x, 0), min(n - x, n)):
                    for j in range(max(-y, 0), min(n - y, n)):
                        count += img1[i][j] & img2[i + x][j + y]
                
                ans = max(ans, count)

        return ans


from typing import List
import numpy as np

class Solution:
    # 卷积
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        A = np.array(img1)
        B = np.array(img2)[::-1, ::-1]
        n = A.shape[0]
        m = 2 * n - 1 
        FA = np.fft.fft2(A, s=(m, m))
        FB = np.fft.fft2(B, s=(m, m))
        return int(np.round(np.fft.ifft2(FA * FB).real).max())




class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        n = len(img1)

        ones1 = [(i, j) for i in range(n) for j in range(n) if img1[i][j]]
        ones2 = [(i, j) for i in range(n) for j in range(n) if img2[i][j]]

        cnt = Counter((x1 - x2, y1 - y2) for x1, y1 in ones1 for x2, y2 in ones2)
        return max(cnt.values(), default=0)