from typing import List
# class Solution:
#     #暴力法:先生成所有序列,再筛选有效的出来
#     def generateParenthesis(self, n: int) -> List[str]:
#         length,temp_list = n*2,[]
#         par_list = ["(",")"]

#         #回溯法,实现二项分布
#         def generate(conbination:list,n:int) -> None:
#             if n == length:
#                 temp_list.append(conbination)
#             else:
#                 for i in par_list:

#                     # generate(conbination.append(i),n+1)
#                     # conbination.append(i) 会在原地修改 conbination，
#                     # 但它的返回值是 None，
#                     # 所以递归调用 generate 时实际上传递的是 None，
#                     # 而不是修改后的列表。

#                     generate(conbination+[i],n+1)

#         #简单判断是否为有效括号
#         def isvalid(s:str,n:int) -> bool:
#             count = 0
#             for i in s:
#                 if i == "(":
#                     count +=1
#                 else:
#                     count -=1
#                 if count > n or count < 0:
#                     return False
#             return True if count == 0 else False
        
#         generate([],0)
#         res = []
#         for s in temp_list:
#             if isvalid(s,n):
#                 res.append("".join(s))
#         return res

# class Solution:
#     #回溯法
#     #作者:力扣官方题解
#     def generateParenthesis(self, n: int) -> List[str]:
#         ans = []
#         def backtrack(S, left, right):
#             if len(S) == 2 * n:
#                 ans.append(''.join(S))
#                 return
#             if left < n:
#                 S.append('(')
#                 backtrack(S, left+1, right)
#                 S.pop()
#             if right < left:
#                 S.append(')')
#                 backtrack(S, left, right+1)
#                 S.pop()

#         backtrack([], 0, 0)
#         return ans

# class Solution:
#     #动态规划
#     #作者:Yuyu
#     #来源:https://leetcode.cn/problems/generate-parentheses/solutions/9251/zui-jian-dan-yi-dong-de-dong-tai-gui-hua-bu-lun-da/
#     def generateParenthesis(self, n: int) -> List[str]:
#         if n == 0:
#             return []
#         total_l = []
#         total_l.append([None])    # 0组括号时记为None
#         total_l.append(["()"])    # 1组括号只有一种情况
#         for i in range(2,n+1):    # 开始计算i组括号时的括号组合
#             l = []        
#             for j in range(i):    # 开始遍历 p q ，其中p+q=i-1 , j 作为索引
#                 now_list1 = total_l[j]    # p = j 时的括号组合情况
#                 now_list2 = total_l[i-1-j]    # q = (i-1) - j 时的括号组合情况
#                 for k1 in now_list1:  
#                     for k2 in now_list2:
#                         if k1 == None:
#                             k1 = ""
#                         if k2 == None:
#                             k2 = ""
#                         el = "(" + k1 + ")" + k2
#                         l.append(el)    # 把所有可能的情况添加到 l 中
#             total_l.append(l)    # l这个list就是i组括号的所有情况，添加到total_l中，继续求解i=i+1的情况
#         return total_l[n]

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        m = n * 2   #单括号数
        res = []

        path = [""] * m

        def trackback(i:int,leftPar:int)->None: #leftPar:左括号数
            if i == m:
                res.append("".join(path))
                return
            if leftPar<n:
                path[i] = "("
                trackback(i+1,leftPar+1)
            if i-leftPar < leftPar:     #这一行非常关键
                path[i] = ")"
                trackback(i+1,leftPar)
        
        trackback(0,0)
        return res



if __name__ == "__main__":
    fun = Solution()
    n = 3
    outcome = fun.generateParenthesis(n)
    print(outcome)

