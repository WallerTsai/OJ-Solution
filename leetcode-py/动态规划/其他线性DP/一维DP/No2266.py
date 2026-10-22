from itertools import groupby


class Solution:
    # 不应该这么解
    # 不应该使用递归:1:数据太大,2：题目只求个数
    def countTexts(self, pressedKeys: str) -> int:
        # map = {
        #     '2':('a','b','c'),
        #     '3':('d','e','f'),
        #     '4':('g','h','i'),
        #     '5':('j','k','l'),
        #     '6':('m','n','o'),
        #     '7':('p','q','r','s'),
        #     '8':('t','u','v'),
        #     '9':('w','x','y','z')
        # }
        res = 0
        path = []
        length = len(pressedKeys)
        def dfs(s,index):
            if index == pressedKeys:
                nonlocal res
                res += 1

class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        normal = [1,1,2,4]  # 不是7，9情况:f(x) = f(x-1) + f(x-2) + f(x-3)
        special = [1,1,2,4] # 7,9情况:g(x) = g(x-1) + g(x-2) + g(x-3) + g(x-4)
        def n_extend(length:int):
            if length > len(normal)-1:
                for _ in range(length-len(normal)+1):
                    normal.append(normal[-1] + normal[-2] + normal[-3])
        def s_extend(length:int):
            if length > len(special)-1:
                for _ in range(length-len(special)+1):
                    special.append(special[-1] + special[-2] + special[-3] + special[-4])

        res = 1
        pre = 0
        for i in range(1,len(pressedKeys)+1):
            if i == len(pressedKeys) or pressedKeys[i] != pressedKeys[pre]:
                length = i-pre
                if pressedKeys[pre] in "79":
                    s_extend(length)
                    res *= special[length]
                else:
                    n_extend(length)
                    res *= normal[length]
                pre = i
        return res % 1_000_000_007  # 1227ms

class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        normal = [1,1,2,4]  # 不是7，9情况:f(x) = f(x-1) + f(x-2) + f(x-3)
        special = [1,1,2,4] # 7,9情况:g(x) = g(x-1) + g(x-2) + g(x-3) + g(x-4)
        def n_extend(length:int):
            if length > len(normal)-1:
                for _ in range(length-len(normal)+1):
                    normal.append(normal[-1] + normal[-2] + normal[-3])
        def s_extend(length:int):
            if length > len(special)-1:
                for _ in range(length-len(special)+1):
                    special.append(special[-1] + special[-2] + special[-3] + special[-4])

        res = 1
        pre = 0
        n_extend(len(pressedKeys))
        s_extend(len(pressedKeys))
        for i in range(1,len(pressedKeys)+1):
            if i == len(pressedKeys) or pressedKeys[i] != pressedKeys[pre]:
                length = i-pre
                if pressedKeys[pre] in "79":
                    res *= special[length]
                else:
                    res *= normal[length]
                pre = i
        return res % 1_000_000_007  # 内存爆炸

class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        normal = [1,1,2,4]  # 不是7，9情况:f(x) = f(x-1) + f(x-2) + f(x-3)
        special = [1,1,2,4] # 7,9情况:g(x) = g(x-1) + g(x-2) + g(x-3) + g(x-4)
        def n_extend(length:int):
            if length > len(normal)-1:
                for _ in range(length-len(normal)+1):
                    normal.append((normal[-1] + normal[-2] + normal[-3])%1_000_000_007)
        def s_extend(length:int):
            if length > len(special)-1:
                for _ in range(length-len(special)+1):
                    special.append((special[-1] + special[-2] + special[-3] + special[-4])%1_000_000_007)

        res = 1
        pre = 0
        n_extend(len(pressedKeys))
        s_extend(len(pressedKeys))
        for i in range(1,len(pressedKeys)+1):
            if i == len(pressedKeys) or pressedKeys[i] != pressedKeys[pre]:
                length = i-pre
                if pressedKeys[pre] in "79":
                    res = (res * special[length]) % 1_000_000_007
                else:
                    res = (res * normal[length]) % 1_000_000_007
                pre = i
        return res  # 263ms
    

MOD = 1_000_000_007
f = [1, 1, 2, 4]
g = [1, 1, 2, 4]
for _ in range(10 ** 5 - 3):  # 预处理所有长度的结果
    f.append((f[-1] + f[-2] + f[-3]) % MOD)
    g.append((g[-1] + g[-2] + g[-3] + g[-4]) % MOD)

class Solution:
    # 灵神代码
    def countTexts(self, pressedKeys: str) -> int:
        ans = 1
        for ch, s in groupby(pressedKeys):
            m = len(list(s))
            ans = ans * (g[m] if ch in "79" else f[m]) % MOD
        return ans  # 12ms
    
fun = Solution()
fun.countTexts("344644885")