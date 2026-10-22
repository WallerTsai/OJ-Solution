from bisect import bisect_left
from collections import defaultdict
from typing import List
from sortedcontainers import SortedList


class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        map = defaultdict(int)
        length = len(nums1)
        for i, n in enumerate(nums1):
            map[n] = i
        
        new_list = [map[j] for j in nums2]

        ans = 0
        for i in range(length):
            for j in range(i + 1,length):
                for k in range(j + 1,length):
                    if new_list[i] < new_list[j] < new_list[k]:
                        ans += 1

        return ans # 超时
    
class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        map = defaultdict(int)
        length = len(nums1)
        for i, n in enumerate(nums1):
            map[n] = i
        
        new_list = [map[j] for j in nums2]

        ans = 0
        
        sorted_list = SortedList()

        for n in new_list:
            index = bisect_left(sorted_list,n)  # 比 n 小的数
            big = ((length - 1 - n) - (len(sorted_list) - index)) # 比 n 的数
            ans += index * big
            sorted_list.add(n)
            
        return ans  # 3740ms

