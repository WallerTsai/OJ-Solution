from typing import List


class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        MX = -1
        for i in range(len(arr)-1,-1,-1):
            temp = arr[i]
            arr[i] = MX
            if temp > MX:
                MX = temp
        return arr # 20ms


