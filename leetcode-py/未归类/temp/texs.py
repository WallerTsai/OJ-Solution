# k = "*"
# if k == ("a" or "." or "*"):
#     print(k)

# list = [1,2]
# if list[2]:
#     print("ok")

# for j in range(5,1,-1):
#     print(j)
# if [1,2,3] not in [[2,1,3]]:
#     print(1)
# if 0 == 0.0:
#     print(1)

# def fun(a = ""):
#     if a is None:
#         return list()

# list = [1,None,None]
# list = 
# print(list)

# list_0 = [0 for _ in range(5)]
# print(list_0)

# a = 1
# s = a << 1
# print(s)

# def reverse_Linked_List(self,head: Optional[ListNode],res_dummy:ListNode):
#         next_node = head.next
#         if  not next_node:
#             res_dummy.next = head
#             return head
#         self.reverse_Linked_List(head.next,res_dummy).next = head
#         return head

# test_dict = {"name":"mike","fruit":"apple"}

# outcome_dict1 = {*test_dict}
# outcome_dict2 = {**test_dict}
# print(outcome_dict1)
# print(outcome_dict2)

# test_list = [1,2,3,2,1]
# print(max(test_list))

# s = "...()....(())"
# list = s.split(".")
# print(list)

# def compute_lps(s):
#     n = len(s)
#     lps = [0] * n
#     length = 0  # Length of the previous longest prefix suffix
#     i = 1
#     while i < n:
#         if s[i] == s[length]:
#             length += 1
#             lps[i] = length
#             i += 1
#         else:
#             if length != 0:
#                 length = lps[length - 1]
#             else:
#                 lps[i] = 0
#                 i += 1
#     return lps

# def longest_palindromic_prefix_suffix(s):
#     # Reverse the string and concatenate with the original with a separator
#     reversed_s = s[::-1]
#     combined = s + '#' + reversed_s
#     lps = compute_lps(combined)
#     # The length of the longest palindromic prefix and suffix
#     return lps[-1]

# # 输入字符串
# s = "abcdebijbba"

# # 计算并输出结果
# print(longest_palindromic_prefix_suffix(s))


# test_dict = {"name":"mike","grade":9}
# print(test_dict[0])

# s = " hello world  "
# res1 = s.split()
# res2 = s.strip()
# print(len(res2))

# import hashlib

# def sha256(data):
#     return hashlib.sha256(data.encode('utf-8')).hexdigest()

# class MerkleTree:
#     def __init__(self, data):
#         self.layers = [data]  # 数据块的哈希值作为叶子节点
#         self.build()

#     def build(self):
#         while len(self.layers[-1]) > 1:
#             new_layer = []
#             for i in range(0, len(self.layers[-1]), 2):
#                 left = self.layers[-1][i]
#                 if i + 1 < len(self.layers[-1]):  # 确保有兄弟节点
#                     right = self.layers[-1][i + 1]
#                 else:
#                     right = left  # 如果是最后一个节点，与自己配对
#                 new_layer.append(sha256(left + right))
#             self.layers.append(new_layer)
#         self.root_hash = self.layers[-1][0] if self.layers[-1] else None

#     def get_proof(self, index):
#         proof = []
#         for layer in self.layers[:-1]:
#             sibling_index = index ^ 1  # 兄弟节点的索引
#             if sibling_index < len(layer):
#                 proof.append(layer[sibling_index])
#             index >>= 1
#         return proof

#     def verify_proof(self, proof, target_hash, path):
#         current_hash = target_hash
#         for sibling_hash in proof:
#             current_hash = sha256(sibling_hash + current_hash if path else current_hash + sibling_hash)
#             path = not path
#         return current_hash == self.root_hash

#     def get_leaf_data(self, path):
#         return self.layers[0][int(path, 2)]

# # 示例数据块
# data_blocks = ["aaa", "bbb", "ccc"]

# # 构建梅克尔树
# tree = MerkleTree(data_blocks)

# # 数据证明
# index = 1  # 假设我们要找的数据块是第二个数据块 "bbb"
# proof = tree.get_proof(index)
# print("Proof for block at index 1:", proof)

# # 数据检验
# target_hash = sha256(data_blocks[index])
# path = '10'  # 二进制路径，从根节点到叶子节点的左或右分支
# is_valid = tree.verify_proof(proof, target_hash, path)
# print("Is the proof valid?", is_valid)

# # 数据获取
# leaf_data = tree.get_leaf_data(path)
# print("Leaf data for path 10:", leaf_data)


# a = bin(20)
# b = "20"
# b = int("11",base=2)
# print(b)

# s = "0" * -2
# print(s)

# class Solution:
#     def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
#         res = []
#         path = []
#         def dfs(traget:int):
#             if traget == 0:
#                 res.append(path)
#             if traget <0:
#                 return
#             for i in candidates:
#                 if target-i < 0 :
#                     break
#                 path.append(i)
#                 dfs(target-i)
#                 path.pop()

#         dfs(target)
#         return res


# def distribute_tasks(t, k, task_times):

#      # 判断是否能以 max_time 为上限分配任务给 k 个组员
#     def can_distribute(max_time):
#         groups, current_sum = 1, 0  # 当前组员，当前任务总时间为0
#         for time in task_times:
#             if current_sum + time > max_time:
#                 groups += 1
#                 current_sum = time
#                 if groups > k:
#                     return False
#             else:
#                 current_sum += time
#         return True

#     # 二分查找最小的最大工作量
#     left, right = max(task_times), sum(task_times)
#     while left < right:
#         mid = (left + right) // 2
#         if can_distribute(mid):
#             right = mid  # 尝试更小的最大工作量
#         else:
#             left = mid + 1

#     max_time = left  # 找到的最小的最大工作量
#     print(max_time)

#     # 根据 max_time 进行任务分配
#     result = [[0, 0] for _ in range(k)]  # 记录每个组员的任务区间
#     current_sum, start_task = 0, t
#     group = k-1

#     # 从前往后分配任务，尽量让后面的组员承担任务
#     for i in range(t,0,-1):
#         if group < 0:
#             break
#         if current_sum + task_times[i-1] > max_time:
#             result[group] = [i+1, start_task]  # 给当前组员分配任务
#             group -= 1
#             current_sum = 0
#             start_task = i
#         current_sum += task_times[i-1]

#     # 给最后一个组员分配剩余的任务
#     if group >= 0:
#         result[group] = [1,start_task]


#     return result

# # 输入
# t, k = map(int, input().split())
# task_times = list(map(int, input().split()))

# # 任务分配
# result = distribute_tasks(t, k, task_times)

# # 输出
# for start, end in result:
#     print(start, end)

# def test():
#     x = 10
#     if True:
#         x = 20
#     print(x)
    
# test()

# import queue
# q = queue.Queue()
# for i in range(1,4):
#     for j in range(4,7):
#         q.put((i,j))

# while not q.empty():
#     i,j = q.get()
#     print(i,j)


# a = (1,2)
# b = (3)
# print(*a)
# a.

# print(1%2)

# list = [0,1,2,3]
# for i,j in enumerate(list,1):
#     print(i,j)
# s = "abc"
# print(s.split())
# list1 = []
# if not list1:
#     print(1)

# even = -1
# for i in cards[cnt:]:
#     if i % 2 == 0:
#         even = i
#         break

# res = "aa"
# res = res.join("abd")
# print(res)

# word1 = "abcd"
# word2 = "efgh"
# f = sum([[x, y] for x, y in zip(word1, word2)],[])
# print(f)

# print(len(word1[::1]))

# alist = [1] * 20
# alist[2*2:20:2] = [0] * len(alist[2*2:20:2])
# print(len(alist[2*2:20:2]))
# print(alist)

# a,b = input().split()
# # a,b = s.split()
# print(a,type(b))

# print(-15%2)

# print(5 and 3<4)

# print(*[1,2,3])

# outcome = max(["abc","abcd","abcde"],key=len)
# print(outcome)

# import sys
# print(sys.version)


# s = "\
# fnd17_oxlcxspebq, fnd17_shsoutbs,fnd17_oxlcxspebq, fnd28_value_05191q, fnd17_oxlcxspebq, fnd28_value_05192q,fnd17_oxlcxspebq,\
# fnd28_value_05301q,fnd17_oxlcxspebq, fnd28_value_05302,fnd17_pehigh, fnd17_pelow,fnd17_priceavg150day, fnd17_priceavg200day,\
# fnd17_priceavg150day, fnd17_priceavg50day,fnd17_priceavg200day, fnd17_priceavg50day,fnd17_pxedra, fnd17_tbea,fnd17_pxedra,\
# fnd28_newa3_value_18191a,fnd17_pxedra, fnd28_newa3_value_18198a,fnd17_pxedra, fnd28_value_02300a,fnd17_pxedra, fnd28_value_05302,fnd17_pxedra,\
# mdl175_ebitda,fnd17_pxedra, mdl175_pain\
# "
# the_set = set( i.strip(' ') for i in s.split(","))

# from itertools import combinations
# combinations_list = list(combinations(the_set,2))
# print("total combinations:",len(combinations_list))

# for com in combinations_list:
#     A,B = com
#     expression = f"ts_regression(ts_zscore({A}, 500), ts_zscore({B}, 500), 500)"
#     print(expression)

# the_list = [1,0,1]
# from collections import Counter
# print(Counter(the_list))

# print(bin(2))

# the_list = [1,2,3,4]
# the_list[:2] = 4
# print(the_list)

# print(-2 % 26)
# num = 7
# print(num.bit_count())

# print(3 ^ 0)

# adict = {
#     'a':1,
#     'b':2
# }
# print(len(adict))

res = '123456'
# if not res :
#     print(1)
print(res[-1:1:-1])