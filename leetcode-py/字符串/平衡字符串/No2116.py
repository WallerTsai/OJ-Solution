class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2 == 1:
            return False
        
        MAX = MIN = 0
        for c, lock in zip(s,locked):

            if lock == "1":
                k = 1 if c == "(" else -1
                MAX += k
                if MAX < 0:
                    return False
                MIN += k
            else:
                MAX += 1
                MIN -= 1

            if MIN < 0:
                MIN = 1
        return MIN == 0
# https://leetcode.cn/problems/check-if-a-parentheses-string-can-be-valid/solutions/1178043/zheng-fan-liang-ci-bian-li-by-endlessche-z8ac/
# 灵神的思路还是牛逼啊，时隔一年我还是想不出来


class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2:
            return False

        _set = {0}

        for ch, lock in zip(s, locked):
            temp = set()

            if lock == '1':
                k = 1 if ch == '(' else -1
                for x in _set:
                    temp.add(x + k)
            else:
                for x in _set:
                    temp.update((x + 1, x - 1))

            _set = {x for x in temp if x >= 0}

        return 0 in _set    # 超时



class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2:
            return False

        st = []
        for ch, lock in zip(s, locked):
            if lock == '1':
                if ch == '(':
                    st.append(1)
                else:
                    if len(st) == 0:
                        return False
                    st.pop()
            else:
                st.append(0)

        cnt = 0
        for x in st:
            if x == 1:
                cnt += x
            else:
                if cnt:
                    cnt -= 1
                else:
                    cnt += 1
        return cnt == 0 # 错误


class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        if len(s) % 2:
            return False

        stack_locked = []
        stack_unlocked = [] 

        for i, (ch, lock) in enumerate(zip(s, locked)):
            if lock == '1':
                if ch == '(':
                    stack_locked.append(i)
                else: 
                    if stack_locked:
                        stack_locked.pop()
                    elif stack_unlocked:
                        stack_unlocked.pop()
                    else:
                        return False
            else:
                stack_unlocked.append(i)

        while stack_locked and stack_unlocked:
            if stack_locked[-1] > stack_unlocked[-1]:
                return False
            stack_locked.pop()
            stack_unlocked.pop()

        return not stack_locked


class Solution:
    # wxyz
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)
        if n % 2:  # 长度为奇数
            return False
        
        # 从左往右遍历
        left = right = omn = 0
        for i in range(n):
            if locked[i] == '1':
                if s[i] == '(':
                    left += 1
                else:
                    right += 1
            else:  # 万能括号
                omn += 1
            if omn + left < right:  # 检查
                return False
        
        # 从右往左遍历
        left = right = omn = 0
        for i in range(n - 1, -1, -1):
            if locked[i] == '1':
                if s[i] == '(':
                    left += 1
                else:
                    right += 1
            else:  # 万能括号
                omn += 1
            if omn + right < left:  # 检查
                return False
        
        return True

class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)
        if n & 1:
            return False
        x = 0
        for i in range(n):
            if s[i] == '(' or locked[i] == '0':
                x += 1
            elif x:
                x -= 1
            else:
                return False
        x = 0
        for i in range(n - 1, -1, -1):
            if s[i] == ')' or locked[i] == '0':
                x += 1
            elif x:
                x -= 1
            else:
                return False
        return True