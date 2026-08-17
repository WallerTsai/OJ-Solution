from typing import List

# 正常情况： arr[i] = i + 1
# 缺失时候从第一个缺失位置开始时： arr[i] > i + 1
# 缺失 k 个 arr[i] - (i + 1) = k

# 单独为 k 建立一个线性数组
# 每当有一个小于等于k的数，也就占了一个位子，那么 k += 1
class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        for x in arr:
            if x > k:
                return k
            k += 1
        return k




class Solution:
    # 二分
    def findKthPositive(self, arr: List[int], k: int) -> int:
        if arr[0] > k:
            return k
        
        left, right = 0, len(arr)
        def check(i: int):
            if arr[i] - 1 - i >= k:
                return True
            else:
                return False
            
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1

        return right + k    # logn