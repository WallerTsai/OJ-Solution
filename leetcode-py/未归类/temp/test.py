# the_list = [1,2,3]

# print(the_list[1:4])

# # 这种方式确保了每一行是独立的，修改任意一行的元素不会影响其他行
# print([[0] * 2] * 3)

# # 这种方式创建的二维列表中，每一行实际上是同一个列表对象的引用。也就是说，所有行指向同一个内存地址
# print([[0]*2 for _ in range(3)] )

# from itertools import accumulate

# arr = [1,2,3]
# copy = arr
# copy.pop()
# print(arr)

# class Solution:
#     def fun(s:str) -> None:
#         cnt = [0] * 26
#         top = ''
#         max_count = 0
#         for c in s:
#             cnt[ord(c) - 97] += 1
#         if cnt[ord(c) - 97] > max_count:
#             max_count = cnt[ord(c) - 97]
#             top = c
#         elif cnt[ord(c) - 97] == max_count:
#             if not top or ord(top) < ord(c):
#                 top = c
#         print(top)
#         print(cnt[ord(top) - 97])

# st = input()
# print(st)
# f = Solution()
# f.fun(st)
# print(1,2,sep='\n')
# print(1,'\n',2)

# import math
# def gbs(a,b):
#   return a*b//math.gcd(a,b)
# a=[0]*2022
# for i in range(1,2021):
#   for j in range(i+1,i+22):
#     if j>2021:
#       break
#     if a[j]==0:
#       a[j]=a[i]+gbs(i,j)
#     else:
#       a[j]=min(a[j],a[i]+gbs(i,j))
# print(a[2021])
# print(201//300)

# hour = 2.01
# length = 3
# right = 100_000
# dist = [1,1,100_000]
# if hour <= length:
#   tim = round(hour-(length-1),2)
#   print(tim)
#   print(100_000//tim)
#   print(max(right-1,dist[-1]//tim))

# l = [0,1,2,3,4,5,6,7,8]
# a = 2
# print(l[a+1:a+4:2])

# print(ord("A"))
# floor = "0010000101101001111010010101110001100111000010100011111011100101011000111101001000010011010"
# count = 0
# for i in floor:
#     if i == "1":
#         count +=1
# num = int(floor,2)
# print(num.bit_count(),count)


# print((set("abca")) == set("cba"))
# s = '123'
# nums = list(map(int,s))
# print(nums)

from collections import Counter
from functools import cache
import math


# def combination(n, k):
#         return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
# print(combination(4,1))

# from functools import cache


# @cache
# def combination(n, k):
#     return math.comb(n, k)
# cb = [[0] * (k + 1) for k in range(6)] 
# for n in range(6):
#     for k in range(n + 1): 
#         cb[n][k] = combination(n, k)
# print(cb)

# nums = [1,2,3,4]
# print(nums[3:-1:-1])

# print(ord("1"))

# n = [int(i) for i in input()]
# result = []

# while n.count(0) != len(n):
#     result_son = ""
#     for i in range(len(n)):
#         if n[i] > 0:
#             result_son += "1"
#             n[i] -= 1
#         else:
#             result_son += "0"
#     result.append(result_son)

# print(len(result))
# print(" ".join(result))

# from bisect import bisect_right

# def fun2(n):
#     n = [int(i) for i in str(n)]
#     result = []

#     while n.count(0) != len(n):
#         result_son = ""
#         for i in range(len(n)):
#             if n[i] > 0:
#                 n[i] -= 1
#                 result_son += "1"
#             elif result_son != "":
#                 result_son += "0"
#         result.append(result_son)
#     return result
#     # print(len(result))
#     # print(" ".join(result))


# l = [0] * 64
# for i in range(64):
#     l[i] = int(bin(i)[2:])

# def fun1(n):
#     ans = []

#     while n:
#         i = bisect_right(l, n)
#         ans.append(l[i-1])
#         n -= l[i-1]

#     # print(len(ans))
#     # for i in ans:
#     #     print(i, end=" ")
#     return ans

# # for i in range(1,1_000_000):
# #     if fun1(i) != fun2(i):
# #         print(i)
# print(fun1(256329))
# print(fun2(256329))

# from collections import Counter

# T = int(input())


# for _ in range(T):
#   ans = 0
#   n,k = map(int,input().split())
#   C = Counter()
#   cnt = 0
#   for _ in range(n):
#     a, b = map(int,input().split())
#     C[a] += b
#     cnt += b // 3

#   if cnt < k:
#     print(-1)

#   for b in C.values():
#     if b >= 3:
#       ans += 2
#     else:
#       ans += b

#   ans += (k - 1) * 3 + 1
#   print(ans)

# import sys
# sys.setrecursionlimit(202)

# def dfs(i):
#   print(i,end=",")
#   dfs(i+1)
# dfs(1)

# n = int(input())
# data_a = list(input().split())
# data_b = list(input().split())

# @cache
# def check(s:str) -> bool:
#   if ("0" in s) or ("2" in s) or ("4" in s):
#     return True
#   return False

# turn = 0
# ans = 0
# record1 = -1
# record2 = -1

# while True:
#   if not turn:
#     if record1 <= record2:
#       record1 = record2
#     record1 += 1
#     while record1 < n:
#       if check(data_a[record1]):
#         ans += 1
#         turn = (turn + 1) % 2
#         break
#       record1 += 1
#     if record1 > n:
#       break
#   else:
#     if record2 <= record1:
#       record2 = record1
#     record2 += 1
#     while record2 < n and record2 > record1:
#       if check(data_b[record2]):
#         ans += 1
#         turn = (turn + 1) % 2
#         break
#       record2 += 1
    
#     if record2 > n:
#       break
    
# print(ans)

# def fun(i:int) -> int:
#   return (1 + i) * i // 2

# ans = 0
# i = 0
# while ans <= 20230610:
#   i += 1
#   ans += fun(i)

# print(i-1)

# k = 1
# f = [0] * 1000
# for i in range(1,1000):
#     f[i] = f[i - 1] + k
#     k += 1


# pre = 0
# for i in range(1,1000):
#     pre += f[i]
#     if pre > 20230610:
#         print(i - 1)
#         break


# s = "123"
# print(s[0])


# square = [[1,2,3], [4,5,6],[7,8,9]]
# print(*square)


# a = [1,2,3]
# for i, b in enumerate(a):
#     if b == 2:
#         print(a.pop(i))

# print(a)

# from collections import Counter
# s = "ABCD"
# cnt = Counter(s)
# for i in cnt.values():
#     print(i)


lexGreaterPermutation

lexPalindromicPermutation