from typing import List


class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        b1 = [], b2 = [], b3 = []
        for x in nums:
            if x < pivot:
                b1.append(x)
            elif x == pivot:
                b2.append(x)
            else:
                b3.append(x)
        
        return b1 + b2 + b3 # 写 c 写懵逼了
    

class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        b1, b2, b3 = [], [], []
        for x in nums:
            if x < pivot:
                b1.append(x)
            elif x == pivot:
                b2.append(x)
            else:
                b3.append(x)
        
        return b1 + b2 + b3
