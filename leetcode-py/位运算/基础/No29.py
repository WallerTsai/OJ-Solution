from typing import Tuple
# class Solution:
#     def divide(self, dividend: int, divisor: int) -> int:
#         res = 0
#         flat = 1

#         if divisor < 0:
#             flat,divisor = -flat,-divisor
#         if dividend < 0:
#             flat,dividend = -flat,-dividend
#         ## 对被除数处理卡壳了
#         # temp = dividend >> 1
#         # while temp >= divisor:
#         #     res <<=1
#         #     dividend = temp  
#         #     temp >>=1
#         def fun(res:int,dividend:int):
#             out,temp = 1,divisor
#             while dividend >= temp:
#                 out <<= 1
#                 temp <<= 1
#             out >>=1
#             res += out
#             return res,temp
        
#         while True:
#             res,temp = fun(res,dividend)
#             if temp == divisor:
#                 break
#             else:
#                 temp = temp >> 1
#                 dividend -= temp
#         res *= flat

#         if res > 2 ** 31 -1:
#             return 2 ** 31 -1
#         if res < -2**31:
#             return -2**31
        
#         return res

class Solution:
    
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX,INT_MIN = 2 ** 31 -1,-2**31
        if divisor == 1:
            if dividend == INT_MAX:
                return INT_MAX 
            elif dividend == INT_MIN:
                return INT_MIN 
            else:
                return dividend 
            
        if divisor == -1:
            if dividend == INT_MAX:
                return -INT_MAX 
            elif dividend == INT_MIN:
                return INT_MAX
            else:
                return -dividend


        flat = 1
        if divisor < 0:
            flat,divisor = -flat,-divisor
        if dividend < 0:
            flat,dividend = -flat,-dividend

        res = 0

        def fun(res:int,dividend:int):
            out,temp = 1,divisor
            while dividend >= temp:
                out <<= 1
                temp <<= 1
            out >>=1
            res += out
            return res,temp
        
        while True:
            res,temp = fun(res,dividend)
            if temp == divisor:
                break
            else:
                temp = temp >> 1
                dividend -= temp
        res *= flat
        
        return res

if __name__ == "__main__":
    fun = Solution()
    dividend = 10
    divisor = 3
    outcome = fun.divide(dividend,divisor)