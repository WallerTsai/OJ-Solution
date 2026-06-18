from collections import defaultdict
from typing import List


class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        
        def check(f: defaultdict) -> bool:
            fs = list(f.values())
            if len(fs) == 1:
                return True
            
            fs_set = set(fs)
            if len(fs_set) != 2:
                return False
            
            a, b = fs_set

            return a == 2 * b or b == 2 * a


        for i in range(n):
            if ans >= n - i + 1:
                break
            f = defaultdict(int)
            for j in range(i, n):
                x = nums[j]
                f[x] += 1
                if check(f):
                    ans = max(ans, j - i + 1)

        return ans
    

class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            if n - i + 1 <= ans:
                break
            
            f = defaultdict(int)
            fs = defaultdict(int)

            for j in range(i, n):
                x = nums[j]
                fre = f[x]

                if fre > 0:
                    fs[fre] -= 1
                    if fs[fre] == 0:
                        del fs[fre]

                f[x] += 1
                fs[f[x]] += 1

                if len(f) == 1:
                    ans = max(ans, j - i + 1)
                elif len(fs) == 2:
                    a, b = fs
                    if a * 2 == b or a == b * 2:
                        ans = max(ans, j - i + 1)

        return ans


