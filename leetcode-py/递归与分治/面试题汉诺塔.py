from typing import List

# class Solution:
#     def moving(self, A: List[int], B: List[int], C: List[int])-> None:
#         #将n个盘子从A移动到C
#         n = len(A)
#         if n == 1:
#             C.append(A[-1])
#             A.pop()
#             return
#         else:
#             self.moving(A[1:n],C,B)
#             C.append(A[-1])
#             A.pop()
#             self.moving(B[1:n],A,C)

#     def hanota(self, A: List[int], B: List[int], C: List[int]) -> None:
#         """
#         Do not return anything, modify C in-place instead.
#         """
#         n = len(A)
#         if n == 1:
#             C.append(A[-1])
#             A.pop()
#             return
#         else:
#             self.hanota(A[1:n],C,B) #这里传入的是复制后的列表，不是原来的
#             C.append(A[-1])
#             A.pop()
#             self.hanota(B[1:n],A,C)

class Solution:
    def hanota(self, A: List[int], B: List[int], C: List[int]) -> None:
        n = len(A)
        self.moving(n, A, B, C)

    def moving(self,n, A, B, C):
        if n == 1:
            C.append(A[-1])
            A.pop()
            return 
        else:
            self.moving(n-1, A, C, B)  
            C.append(A[-1])          
            A.pop()                  
            self.moving(n-1,B, A, C)   




if __name__ == "__main__":
    A = [2, 1, 0]
    B = []
    C = []
    fun = Solution()
    fun.hanota(A,B,C)
    print(A,B,C)

