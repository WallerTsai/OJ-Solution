from typing import List
from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = defaultdict(set)
        column = defaultdict(set)
        square = defaultdict(set)

        for i in range(9):      #行
            for j in range(9):  #列
                if board[i][j] == ".":
                    continue

                if board[i][j] in row[i]:
                    return False
                else:
                    row[i].add(board[i][j])

                if board[i][j] in column[j]:
                    return False
                else:
                    column[j].add(board[i][j])
                
                square_sign = i//3 * 3 + j//3
                if board[i][j] in square[square_sign]:
                    return False
                else:
                    square[square_sign].add(board[i][j])
        return True