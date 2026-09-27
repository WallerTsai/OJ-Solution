class Solution:
    # 栈 + 切片
    def reverseParentheses(self, s: str) -> str:
        li = list(s)
        st = []
        for i, ch in enumerate(s):
            if ch == '(':
                st.append(i)
            elif ch == ')':
                j = st.pop()
                li[j: i + 1] = li[j: i + 1][::-1]
        return ''.join(ch for ch in li if ch not in {'(', ')'})


class Solution:
    # 栈 
    def reverseParentheses(self, s: str) -> str:
        st = []
        t = ''
        for ch in s:
            if ch == '(':
                st.append(t)
                t = ''
            elif ch == ')':
                t = st.pop() + t[::-1]
            else:
                t += ch
        return t


class Solution:
    # leetcode 官方
    # 有点意思
    def reverseParentheses(self, s: str) -> str:
        n = len(s)
        pair = [0] * n
        stk = []
        
        for i in range(n):
            if s[i] == '(':
                stk.append(i)
            elif s[i] == ')':
                j = stk.pop()
                pair[i] = j
                pair[j] = i
        
        ret = []
        index = 0
        step = 1
        
        while index < n:
            if s[index] == '(' or s[index] == ')':
                index = pair[index]
                step = -step
            else:
                ret.append(s[index])
            index += step
        
        return ''.join(ret)