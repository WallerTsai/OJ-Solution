from collections import deque
from functools import cache
from itertools import accumulate
from typing import List


class Solution:
    def extract_and_delete_max_first_element(self,arr:List[List[int]]):
        """
        从二维数组中找到所有子数组的第一个元素的最大值，
        删除该最大值所在的子数组的第一个元素，
        并返回这个最大值。
        """
        max_first_element = -1
        index = -1
        for i,sub_arr in enumerate(arr):
            if sub_arr[0] > max_first_element:
                max_first_element = sub_arr[0]
                index = i
        arr[index].pop(0)
        if not arr[index]:
            arr.pop(index)
        return max_first_element


    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        fixed_piles = [x[:k] for x in piles]
        dq = deque()
        res = 0
        while fixed_piles:
            dq.append(self.extract_and_delete_max_first_element(fixed_piles))
            if len(dq) == k:
                res = max(res,sum(dq))
                dq.pop()
        return res
        # 错误


# 这道题目肯定要用01背包了
# 接着就是递归递推选择

class Solution:
    # 递归
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        @cache
        def dfs(index:int,number:int):
            if index < 0:
                return 0
            # 如果不选这一组
            res_1 = dfs(index-1,number)
            # 如果选了这一组，那么你要枚举你要选多少个,选了则至少选一个
            res_2 = -1
            for num,value in enumerate(accumulate(piles[index][:number]),1):
                res_2 = max(res_2,value+dfs(index-1,number-num))
            return max(res_1,res_2)
        return dfs(len(piles)-1,k)  # 7755ms

class Solution:
    # 递推
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        cache = [[0] * (k+1) for _ in range(len(piles)+1)]   # 注意初始化时候需要添加一个和一个维度的初始数或数组 
        # cache[i][j] 表示选到第i组已经选了k个的值
        for i,pile in enumerate(piles):
            for j in range(k+1):
                # 不选
                cache[i+1][j] = cache[i][j]
                # 选
                for num,value in enumerate(accumulate(pile[:j]),1):
                    cache[i+1][j] = max(cache[i+1][j],cache[i][j-num] + value)
        return cache[len(piles)][k] # 5482ms


