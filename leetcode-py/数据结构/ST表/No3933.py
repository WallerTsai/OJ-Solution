from typing import List


class Solution:
    # 灵神
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        wn, wm = n.bit_length(), m.bit_length()

        # st[k1][k2][i][j] 表示左上角在 (i, j)，右下角在 (i+(1<<k1)-1, j+(1<<k2)-1) 的子矩阵最大值
        st = [[[[0] * m for _ in range(n)] for _ in range(wm)] for _ in range(wn)]

        # 初始值
        st[0][0] = matrix

        # 单独计算 k1 = 0
        for k2 in range(1, wm):
            half = 1 << (k2 - 1)
            for i in range(n):
                for j in range(m - (1 << k2) + 1):
                    st[0][k2][i][j] = max(st[0][k2 - 1][i][j], st[0][k2 - 1][i][j + half])

        for k1 in range(1, wn):
            half = 1 << (k1 - 1)
            for k2 in range(wm):
                for i in range(n - (1 << k1) + 1):
                    for j in range(m - (1 << k2) + 1):
                        st[k1][k2][i][j] = max(st[k1 - 1][k2][i][j], st[k1 - 1][k2][i + half][j])

        # 返回子矩阵最大值
        # 左闭右开，行号范围 [r1, r2)，列号范围 [c1, c2)
        def query(r1: int, c1: int, r2: int, c2: int) -> int:
            r1 = max(r1, 0)
            c1 = max(c1, 0)
            r2 = min(r2, n)
            c2 = min(c2, m)
            k1 = (r2 - r1).bit_length() - 1
            k2 = (c2 - c1).bit_length() - 1
            # 视作四个子矩阵的并集
            return max(st[k1][k2][r1][c1],
                       st[k1][k2][r2 - (1 << k1)][c1],
                       st[k1][k2][r1][c2 - (1 << k2)],
                       st[k1][k2][r2 - (1 << k1)][c2 - (1 << k2)])

        ans = 0
        for i, row in enumerate(matrix):
            for j, x in enumerate(row):
                if x > 0 and max(query(i - x, j - x + 1, i + x + 1, j + x), query(i - x + 1, j - x, i + x, j + x + 1)) <= x:
                    ans += 1
        return ans



class FenwickTreeSum2D:
    """ 二维树状数组"""

    def __init__(self, m: int, n: int):
        # m：行数
        # n: 列数
        self.m = m
        self.n = n
        self.tree = [[0] * (n + 1) for _ in range(m + 1)]

    def add(self, row: int, col: int, val: int) -> None:
        row += 1
        col += 1

        i = row
        while i <= self.m:
            j = col
            while j <= self.n:
                self.tree[i][j] += val
                j += j & -j
            i += i & -i

    def pre(self, row: int, col: int) -> int:
        if row < 0 or col < 0:
            return 0

        row += 1
        col += 1

        res = 0
        i = row
        while i > 0:
            j = col
            while j > 0:
                res += self.tree[i][j]
                j &= j - 1
            i &= i - 1

        return res

    def query(self, r1: int, c1: int, r2: int, c2: int) -> int:
        if r1 > r2 or c1 > c2:
            return 0

        return (
            self.pre(r2, c2)
            - self.pre(r1 - 1, c2)
            - self.pre(r2, c1 - 1)
            + self.pre(r1 - 1, c1 - 1)
        )

class Solution:
    def countLocalMaximums(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        fw = FenwickTreeSum2D(m, n)

        li = [(matrix[i][j], i, j) for i in range(m) for j in range(n) if matrix[i][j]]
        li.sort(reverse=True)

        ans = 0
        i = 0
        while i < len(li):
            w = li[i][0]
            j = i

            while j < len(li) and li[j][0] == w:
                _, r, c = li[j]

                r1 = max(0, r - w)
                r2 = min(m - 1, r + w)
                c1 = max(0, c - w)
                c2 = min(n - 1, c + w)

                count = fw.query(r1, c1, r2, c2)
                # 忽略角落
                for dr, dc in [(-w, -w), (-w, w), (w, -w), (w, w)]:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < m and 0 <= nc < n and matrix[nr][nc] > w:
                        count -= 1

                if count == 0:
                    ans += 1

                j += 1

            for k in range(i, j):
                _, r, c = li[k]
                fw.add(r, c, 1)

            i = j
        
        return ans
    

