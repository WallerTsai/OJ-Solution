class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)
        cnt = 0
        for i in range(n):
            if s[i] == '(' or s[i] == '*':
                cnt += 1
            else:
                cnt -= 1
            if cnt < 0:
                return False

        cnt = 0
        for i in range(n - 1, -1, -1):
            if s[i] == ')' or s[i] == '*':
                cnt += 1
            else:
                cnt -= 1
            if cnt < 0:
                return False

        return True


class Solution:
    def checkValidString(self, s: str) -> bool:
        mn = mx = 0  

        for ch in s:
            if ch == '(':
                mn += 1
                mx += 1
            elif ch == ')':
                mn -= 1
                mx -= 1
                if mx < 0:
                    return False
            else: 
                mn -= 1 
                mx += 1 
            mn = max(mn, 0) 

        return mn == 0 