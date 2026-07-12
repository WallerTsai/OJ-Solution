from typing import List


class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        di = {x: i for i, x in enumerate(sorted(set(arr)),start=1)}
        return list(di[x] for x in arr)



