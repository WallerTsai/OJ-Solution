import heapq
from string import digits
from typing import List
from collections import defaultdict
# class Solution:
#     def __init__(self):
#         self.global_set = {'1','2','3','4','5','6','7','8','9'}
#         self.row = defaultdict(set)
#         self.column = defaultdict(set)
#         self.square = defaultdict(set)

#     def board_init(self, board: List[List[str]]) -> None:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] == '.':
#                     continue
#                 self.row[i].add(board[i][j])
#                 self.column[j].add(board[i][j])
#                 self.square[i//3 * 3 + j//3].add(board[i][j])

#     def get_differ(self,row: int, col: int) -> set:
#         difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
#         return difference_set

#     def dfs_solve_Sudoku(self,board: List[List[str]]) -> bool:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] != '.':
#                     continue
#                 differ = self.get_differ(i,j)
#                 if not differ:
#                     return False
#                 else:
#                     for k in differ:
#                         board[i][j] = k
#                         self.row[i].add(k)
#                         self.column[j].add(k)
#                         self.square[(i//3 * 3 + j//3)].add(k)
#                         if self.dfs_solve_Sudoku(board):
#                             return True
#                         board[i][j] = '.'
#                         self.row[i].remove(k)
#                         self.column[j].remove(k)
#                         self.square[(i//3 * 3 + j//3)].remove(k)
#                     return False
#         return True

    
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.board_init(board)
#         self.dfs_solve_Sudoku(board)


# fun = Solution()
# board = [[".",".",".",".",".",".",".",".","."],[".","9",".",".","1",".",".","3","."],[".",".","6",".","2",".","7",".","."],[".",".",".","3",".","4",".",".","."],["2","1",".",".",".",".",".","9","8"],[".",".",".",".",".",".",".",".","."],[".",".","2","5",".","6","4",".","."],[".","8",".",".",".",".",".","1","."],[".",".",".",".",".",".",".",".","."]]
# fun.solveSudoku(board)
# print(board)

# class Solution:
#     # leetcode上最快的代码
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         n = len(board)
#         row_fill = [set() for _ in range(9)]
#         col_fill = [set() for _ in range(9)]
#         block_fill = [set() for _ in range(9)]
#         all_num = set(["1", "2", "3", "4", "5", "6", "7", "8", "9"])
#         for i in range(9):
#             for j in range(9):
#                 if board[i][j] != '.':
#                     num = board[i][j]
#                     row_fill[i].add(num)
#                     col_fill[j].add(num)
#                     block_fill[(i // 3) * 3 + j // 3].add(num)
#         h = []
#         per_fill_set = [[set() for _ in range(9)] for _ in range(9)]
#         for i in range(9):
#             for j in range(9):
#                 if board[i][j] == '.':
#                     cur_set = all_num - row_fill[i] - col_fill[j] - block_fill[(i // 3) * 3 + j // 3]
#                     per_fill_set[i][j] = cur_set
#                     heapq.heappush(h, (len(cur_set), i, j)) #存储每个待填格子可能填的数量，从低往高依次填，跟真实做数独一样

#         def fill_board_1(board, per_fill_set, h, i, j, fill_num): #只有一个数字可填，直接填就行了，同时更新此行，此列和3*3方块其他待填格子的可填数量
#             board[i][j] = fill_num 
#             cur_num = set([fill_num])
#             i3 = (i // 3) * 3
#             j3 = (j // 3) * 3
#             for k in range(9):
#                 if k // 3 != j // 3 and board[i][k] == '.':
#                     per_fill_set[i][k] -= cur_num
#                     heapq.heappush(h, (len(per_fill_set[i][k]), i, k))
#                 if k // 3 != i // 3 and board[k][j] == '.':
#                     per_fill_set[k][j] -= cur_num
#                     heapq.heappush(h, (len(per_fill_set[k][j]), k, j))
#             for k1 in range(3):
#                 for k2 in range(3):
#                     if board[i3 + k1][j3 + k2] == '.':
#                         per_fill_set[i3 + k1][j3 + k2] -= cur_num
#                         heapq.heappush(h, (len(per_fill_set[i3 + k1][j3 + k2]), i3 + k1, j3 + k2))
    
#         def fill_board(board, per_fill_set, h):
#             while h:
#                 l, i, j = heapq.heappop(h)
#                 if board[i][j] == '.':
#                     if l == 0: #填不了,失败
#                         return board, False
#                     if l == 1: #只有一个数字可填
#                         fill_num = per_fill_set[i][j].pop()
#                         fill_board_1(board, per_fill_set, h, i, j, fill_num)
#                     if l >= 2:#回溯
#                         for x in list(per_fill_set[i][j]):
#                             temp_board = [v[:] for v in board]
#                             temp_per_fill_set = [[w.copy() for w in v] for v in per_fill_set]
#                             temp_h = [v[:] for v in h]
#                             fill_board_1(temp_board, temp_per_fill_set, temp_h, i, j, x)
#                             temp_board,Flag = fill_board(temp_board, temp_per_fill_set, temp_h)
#                             if Flag: #填好了
#                                 return temp_board, True
#                         return temp_board, False #填不好，回溯失败
#             return board, True #不用回溯，直接填完
#         temp_board, Flag = fill_board(board, per_fill_set, h) # 只认ID
#         for i in range(9):# 只认原始borad ID
#             for j in range(9):
#                 board[i][j] = temp_board[i][j]


# class Solution:
#     def __init__(self):
#         self.global_set = {'1','2','3','4','5','6','7','8','9'}
#         self.row = defaultdict(set)
#         self.column = defaultdict(set)
#         self.square = defaultdict(set)
#         self.fill_set = [[set() for _ in range(9)] for _ in range(9)]   #每小格可填的数字

#     def board_init(self, board: List[List[str]]) -> None:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] == '.':
#                     continue
#                 self.row[i].add(board[i][j])
#                 self.column[j].add(board[i][j])
#                 self.square[i//3 * 3 + j//3].add(board[i][j])
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 self.fill_set[i][j] = self.get_differ(i,j)


#     def get_differ(self,row: int, col: int) -> set:
#         difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
#         return difference_set

#     def fill_set_updata(self,board: List[List[str]],fill_set: List[List[set]],row: int,col: int,number:str):



#     def dfs_solve_Sudoku(self,board: List[List[str]]) -> bool:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] != '.':
#                     continue
#                 differ = self.get_differ(i,j)
#                 if not differ:
#                     return False
#                 else:
#                     for k in differ:
#                         board[i][j] = k
#                         self.row[i].add(k)
#                         self.column[j].add(k)
#                         self.square[(i//3 * 3 + j//3)].add(k)
#                         if self.dfs_solve_Sudoku(board):
#                             return True
#                         board[i][j] = '.'
#                         self.row[i].remove(k)
#                         self.column[j].remove(k)
#                         self.square[(i//3 * 3 + j//3)].remove(k)
#                     return False
#         return True

    
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.board_init(board)
#         self.dfs_solve_Sudoku(board)


# fun = Solution()
# board = [[".",".",".",".",".",".",".",".","."],[".","9",".",".","1",".",".","3","."],[".",".","6",".","2",".","7",".","."],[".",".",".","3",".","4",".",".","."],["2","1",".",".",".",".",".","9","8"],[".",".",".",".",".",".",".",".","."],[".",".","2","5",".","6","4",".","."],[".","8",".",".",".",".",".","1","."],[".",".",".",".",".",".",".",".","."]]
# fun.solveSudoku(board)
# print(board)




# class Solution:
#     # 3375ms -> 1510ms
#     def __init__(self):
#         self.global_set = {'1','2','3','4','5','6','7','8','9'}
#         self.row = [set() for _ in range(9)]
#         self.column = [set() for _ in range(9)]
#         self.square = [set() for _ in range(9)]

#     def board_init(self, board: List[List[str]]) -> None:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] == '.':
#                     continue
#                 self.row[i].add(board[i][j])
#                 self.column[j].add(board[i][j])
#                 self.square[i//3 * 3 + j//3].add(board[i][j])

#     def get_differ(self,row: int, col: int) -> set:
#         difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
#         return difference_set

#     def dfs_solve_Sudoku(self,board: List[List[str]],row:int,col:int) -> bool:
#         flat = True
#         for i in range(row,9):  #行
#             if flat:
#                 col_ = col
#                 flat = False
#             else:
#                 col_ = 0
#             for j in range(col_,9):  #列
#                 if board[i][j] != '.':
#                     continue
#                 differ = self.get_differ(i,j)
#                 if not differ:
#                     return False
#                 else:
#                     for k in differ:
#                         board[i][j] = k
#                         self.row[i].add(k)
#                         self.column[j].add(k)
#                         self.square[(i//3 * 3 + j//3)].add(k)
#                         if self.dfs_solve_Sudoku(board,i,j):
#                             return True
#                         board[i][j] = '.'
#                         self.row[i].remove(k)
#                         self.column[j].remove(k)
#                         self.square[(i//3 * 3 + j//3)].remove(k)
#                     return False
#         return True

    
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.board_init(board)
#         self.dfs_solve_Sudoku(board,0,0)

# import queue
# class Solution:
    ### 不建议使用队列优化
#     def __init__(self):
#         self.global_set = {'1','2','3','4','5','6','7','8','9'}
#         self.row = [set() for _ in range(9)]
#         self.column = [set() for _ in range(9)]
#         self.square = [set() for _ in range(9)]
#         self.queue = queue.Queue()
#     ### 回溯后队列未复原
#     def board_init(self, board: List[List[str]]) -> None:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] == '.':
#                     self.queue.put((i,j))
#                 else:
#                     self.row[i].add(board[i][j])
#                     self.column[j].add(board[i][j])
#                     self.square[i//3 * 3 + j//3].add(board[i][j])

#     def get_differ(self,row: int, col: int) -> set:
#         difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
#         return difference_set

#     def dfs_solve_Sudoku(self,board: List[List[str]]) -> bool:
#         if not self.queue.empty():
#             i,j = self.queue.get()
#             print(i,j)
#             differ = self.get_differ(i,j)
#             if not differ:
#                 return False
#             else:
#                 for k in differ:
#                     board[i][j] = k
#                     self.row[i].add(k)
#                     self.column[j].add(k)
#                     self.square[(i//3 * 3 + j//3)].add(k)
#                     if self.dfs_solve_Sudoku(board):
#                         return True
#                     board[i][j] = '.'
#                     self.row[i].remove(k)
#                     self.column[j].remove(k)
#                     self.square[(i//3 * 3 + j//3)].remove(k)
#                 return False
        
#         return True

    
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.board_init(board)
#         self.dfs_solve_Sudoku(board)

# class Solution:
#     # 1510ms -> 519ms
#     def __init__(self):
#         self.global_set = {'1','2','3','4','5','6','7','8','9'}
#         self.row = [set() for _ in range(9)]
#         self.column = [set() for _ in range(9)]
#         self.square = [set() for _ in range(9)]
#         self.blank_cell = []

#     def board_init(self, board: List[List[str]]) -> None:
#         for i in range(9):  #行
#             for j in range(9):  #列
#                 if board[i][j] == '.':
#                     self.blank_cell.append((i,j))
#                     continue
#                 self.row[i].add(board[i][j])
#                 self.column[j].add(board[i][j])
#                 self.square[i//3 * 3 + j//3].add(board[i][j])

#     def get_differ(self,row: int, col: int) -> set:
#         difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
#         return difference_set

#     def dfs_solve_Sudoku(self,board: List[List[str]],n) -> bool:
#         if n < len(self.blank_cell):
#             i,j = self.blank_cell[n]
#             differ = self.get_differ(i,j)
#             if not differ:
#                 return False
#             else:
#                 for k in differ:
#                     board[i][j] = k
#                     self.row[i].add(k)
#                     self.column[j].add(k)
#                     self.square[(i//3 * 3 + j//3)].add(k)
#                     if self.dfs_solve_Sudoku(board,n+1):
#                         return True
#                     board[i][j] = '.'
#                     self.row[i].remove(k)
#                     self.column[j].remove(k)
#                     self.square[(i//3 * 3 + j//3)].remove(k)
#                 return False
#         return True

    
#     def solveSudoku(self, board: List[List[str]]) -> None:
#         """
#         Do not return anything, modify board in-place instead.
#         """
#         self.board_init(board)
#         self.dfs_solve_Sudoku(board,0)


class Solution:
    # 1510ms -> 519ms
    def __init__(self):
        self.global_set = {'1','2','3','4','5','6','7','8','9'}
        self.row = [set() for _ in range(9)]
        self.column = [set() for _ in range(9)]
        self.square = [set() for _ in range(9)]
        self.blank_cell = []

    def board_init(self, board: List[List[str]]) -> None:
        for i in range(9):  #行
            for j in range(9):  #列
                if board[i][j] == '.':
                    self.blank_cell.append((i,j))
                    continue
                self.row[i].add(board[i][j])
                self.column[j].add(board[i][j])
                self.square[i//3 * 3 + j//3].add(board[i][j])

    def get_differ(self,row: int, col: int) -> set:
        difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
        return difference_set

    def dfs_solve_Sudoku(self,board: List[List[str]],n) -> bool:
        if n < len(self.blank_cell):
            i,j = self.blank_cell[n]
            differ = self.get_differ(i,j)
            if not differ:
                return False
            else:
                for k in differ:
                    board[i][j] = k
                    self.row[i].add(k)
                    self.column[j].add(k)
                    self.square[(i//3 * 3 + j//3)].add(k)
                    if self.dfs_solve_Sudoku(board,n+1):
                        return True
                    board[i][j] = '.'
                    self.row[i].remove(k)
                    self.column[j].remove(k)
                    self.square[(i//3 * 3 + j//3)].remove(k)
                return False
        return True

    
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        self.board_init(board)
        self.dfs_solve_Sudoku(board,0)



class Solution:

    def __init__(self):
        self.global_set = {'1','2','3','4','5','6','7','8','9'}
        self.blank_cell_index = []
        self.blank_cell = {}
        self.the_heapq = []

    def board_init(self, board: List[List[str]]) -> None:
        row = [set() for _ in range(9)]
        column = [set() for _ in range(9)]
        square = [set() for _ in range(9)]
        for i in range(9):  #行
            for j in range(9):  #列
                if board[i][j] == '.':
                    self.blank_cell_index.append((i,j))
                    continue
                row[i].add(board[i][j])
                column[j].add(board[i][j])
                square[i//3 * 3 + j//3].add(board[i][j])

        for k in range(len(self.blank_cell_index)):
            index = self.blank_cell_index[k]
            differ:set = self.global_set - row[index[0]] - column[index[1]] - square[index[0]//3 * 3 + index[1]//3]
            heapq.heappush(self.the_heapq,(len(differ),index))
            self.blank_cell.update({index:differ})


    def get_differ(self,row: int, col: int) -> set:
        difference_set = self.global_set - self.row[row] - self.column[col] - self.square[row//3 * 3 + col//3]
        return difference_set

    def updata(self,board: List[List[str]],row,col,num):
        board[row][col] = num
        i3 = (row // 3) * 3
        j3 = (col // 3) * 3
        for k in range(9):
            if k // 3 != col // 3 and board[row][k] == '.':
                self.blank_cell[(row,k)].remove(num)
                heapq.heappush(self.the_heapq,(len(self.blank_cell[(row,k)]),(row,k)))
            if k // 3 != row // 3 and board[k][col] == '.':
                self.blank_cell[(k,col)].remove(num)
                heapq.heappush(self.the_heapq,(len(self.blank_cell[(row,k)]),(k,col)))
        for k1 in range(3):
            for k2 in range(3):
                if board[i3 + k1][j3 + k2] == '.':
                    self.blank_cell[(i3+k1,j3+k2)].remove(num)
                    heapq.heappush(self.the_heapq,(len(self.blank_cell[(i3+k1,j3+k2)]),(i3+k1,j3+k2)))

    def dfs_solve_Sudoku(self,board: List[List[str]]) -> bool:
        while self.the_heapq:
            length,index = heapq.heappop(self.the_heapq)
            row,col = index

            if length == 0:
                return False
            if length == 1:
                the_num = self.blank_cell[(row,col)].pop()
                self.updata(board,row,col,the_num)
            if length >= 2:
                for x in self.blank_cell[(row,col)]:
                    self.updata(board,row,col,x)
                    flat = self.dfs_solve_Sudoku(board)
                    if flat:
                        return True
                return False

    
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        self.board_init(board)
        self.dfs_solve_Sudoku(board)    # 有问题

class Solution:
    # 灵神
    def solveSudoku(self, board: List[List[str]]) -> None:
        row_set = [set() for _ in range(9)]  # 每行填入的数字
        col_set = [set() for _ in range(9)]  # 每列填入的数字
        sub_box_set = [[set() for _ in range(3)] for _ in range(3)]  # 每宫填入的数字
        empty_pos = []  # 空格子的位置

        for i, row in enumerate(board):
            for j, b in enumerate(row):
                if b == '.':
                    empty_pos.append((i, j))  # 记录空格子的位置
                else:
                    x = int(b)
                    # 标记行、列、宫包含数字 x
                    row_set[i].add(x)
                    col_set[j].add(x)
                    sub_box_set[i // 3][j // 3].add(x)

        # get_candidates(i, j) 计算 (i, j) 这个空格子的待定数字个数，最小的在堆顶
        get_candidates = lambda i, j: 9 - len(row_set[i] | col_set[j] | sub_box_set[i // 3][j // 3])
        empty_heap = [(get_candidates(i, j), i, j) for i, j in empty_pos]
        heapq.heapify(empty_heap)

        # 每次递归，选一个空格子，枚举填入的数字
        def dfs() -> bool:
            if not empty_heap:  # 所有格子都已填入数字
                return True  # 完成数独

            # 数独玩法：优先考虑待定数字个数最少的空格子
            _, i, j = heapq.heappop(empty_heap)

            candidates = 0  # 受之前填入的数字影响，实际待定数字个数可能比入堆时的少，需要重新计算
            # 枚举 1~9 中没填过的数字 x，填入 board[i][j]
            for x in range(1, 10):
                if x in row_set[i] or x in col_set[j] or x in sub_box_set[i // 3][j // 3]:
                    continue  # x 填过了

                # 把数字 x 转成字符，填入 board[i][j]
                board[i][j] = digits[x]
                # 标记行、列、宫包含数字 x
                row_set[i].add(x)
                col_set[j].add(x)
                sub_box_set[i // 3][j // 3].add(x)

                # 填下一个空格子
                if dfs():
                    return True  # 完成数独

                # 恢复现场（撤销）
                # 注意 board[i][j] 无需恢复现场，因为我们会直接覆盖掉之前填入的数字
                row_set[i].remove(x)
                col_set[j].remove(x)
                sub_box_set[i // 3][j // 3].remove(x)

                # 统计待定数字个数
                candidates += 1

            # 恢复现场（撤销）
            heapq.heappush(empty_heap, (candidates, i, j))  # 重新入堆（更新待定数字个数）
            # 所有填法都不行，说明之前（祖先节点）的填法是错的
            return False

        dfs()

fun = Solution()
board = [[".",".",".",".",".",".",".",".","."],[".","9",".",".","1",".",".","3","."],[".",".","6",".","2",".","7",".","."],[".",".",".","3",".","4",".",".","."],["2","1",".",".",".",".",".","9","8"],[".",".",".",".",".",".",".",".","."],[".",".","2","5",".","6","4",".","."],[".","8",".",".",".",".",".","1","."],[".",".",".",".",".",".",".",".","."]]
fun.solveSudoku(board)
print(board)
