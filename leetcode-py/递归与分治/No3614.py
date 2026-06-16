class Solution:
    # 灵神
    def processStr(self, s: str, k: int) -> str:
        n = len(s)
        l = [0] * n

        length = 0
        for i, ch in enumerate(s):
            if ch == "*":
                length = max(length - 1, 0)
            elif ch == "#":
                length *= 2
            elif ch != "%":
                length += 1
            
            l[i] = length

        if l[-1] <= k:
            return "."
        
        for i in range(n - 1, -1, -1):
            ch = s[i]
            ll = l[i]

            if ch == "#":
                if k >= ll // 2:
                    k -= ll // 2
            elif ch == "%":
                k = ll - 1 - k
            elif ch != '*' and k == ll - 1:
                return ch



class Solution:
    # mipha
    def processStr(self, s: str, k: int) -> str:
        k += 1
        t = 0
        for w in s:
            if w == '*':
                if t:
                    t -= 1
            elif w == '#':
                t *= 2
            elif w == '%':
                t = t
            else:
                t += 1

        # 不够 k 个字符
        if t < k:
            return '.'
            
        # 逆向
        for w in s[::-1]:
            # 删除
            if w == '*':
                t += 1
            # 复制
            elif w == '#':
                t //= 2
                if k > t:
                    k -= t
            # 反转
            elif w == '%':
                k = t - k + 1
            else:
                t -= 1
                if t < k:
                    return w