from math import inf
from typing import List


class Solution:
    def pathsWithMaxScore(self, board: List[str]) -> List[int]:
        MOD = 10 ** 9 + 7
        m, n = len(board), len(board[0])

        dp_score = [[-inf] * (n + 1) for _ in range(m + 1)]
        dp_way = [[0] * (n + 1) for _ in range(m + 1)]

        dp_score[0][0] = 0
        dp_way[0][0] = 1

        for i, row in enumerate(board):
            for j, ch in enumerate(row):
                if ch == 'X':
                    continue

                max_s = max(dp_score[i][j], dp_score[i][j + 1], dp_score[i + 1][j])

                if max_s == dp_score[i][j]:
                    dp_way[i + 1][j + 1] += dp_way[i][j]
                if max_s == dp_score[i][j + 1]:
                    dp_way[i + 1][j + 1] += dp_way[i][j + 1]
                if max_s == dp_score[i + 1][j]:
                    dp_way[i + 1][j + 1] += dp_way[i + 1][j]
                dp_way[i + 1][j + 1] %= MOD

                if ch.isdigit():
                    dp_score[i + 1][j + 1] = max_s + int(ch)
                elif ch == 'S' or ch == 'E':
                    dp_score[i + 1][j + 1] = max_s

        return [dp_score[m][n], dp_way[m][n]] if dp_score[m][n] != -inf else [0, 0]
                

