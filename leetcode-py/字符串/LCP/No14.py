from typing import List

class Solution:
    #暴力
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i,lenth,strs0lenth,flat = 0,len(strs),len(strs[0]),True
        if lenth == 0:
            return ""
        if lenth == 1:
            return strs[0]
        if strs0lenth == 0:
            return strs[0]
        while flat:
            temt = strs[0][i]
            for j in range(1,lenth): #注意这里lenth取1则不会循环
                try:
                    if  strs[j][i] != temt:
                        flat = False
                    else:
                        pass
                except IndexError:
                    flat = False
            if flat and i < strs0lenth-1:
                i += 1
            elif flat and i == strs0lenth-1:
                i += 1
                break
            else:
                break
        return strs[0][0:i]
                
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        s0 = strs[0]
        for i, c in enumerate(s0):
            for s in strs:
                # 终止
                if i == len(s) or s[i] != c:
                    return s0[:i]
        return s0

if __name__ == "__main__":
    strs = ["flower","flow","flight"]
    strs_2 = ["a"]
    strs_3 = ["flower","flower","flower","flower"]
    fun = Solution()
    outcome = fun.longestCommonPrefix(strs_3)
    print(outcome)