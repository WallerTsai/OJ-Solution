from itertools import pairwise

class Solution:
    def countKeyChanges(self, s: str) -> int:
        return sum(x != y for x, y in pairwise(s.lower()))

class Solution:
    def countKeyChanges(self, s: str) -> int:
        res = 0
        lower_s = s.lower()
        pre = lower_s[0]
        for i in lower_s: 
            if i != pre:
                res += 1
            pre = i
        return res
    
