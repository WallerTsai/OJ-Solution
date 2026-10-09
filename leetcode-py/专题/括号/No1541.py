class Solution:
    def minInsertions(self, s: str) -> int:
        ans = cnt = 0
        for i, ch in enumerate(s):
            if cnt == -1 and ch  == '(':
                ans += 2
                cnt = 0
            if cnt == 1 and ch == '(':
                ans += 1
                cnt = 0
            elif cnt == -2:
                ans += 1
                cnt = 0
            
            if ch == '(':
                cnt += 2
            else:
                cnt -= 1
        if cnt == -1:
            ans += 2
        else:
            ans += cnt
        return ans  # 错误




class Solution:
    def minInsertions(self, s: str) -> int:
        ans = cnt = 0
        for ch in s:
            if cnt == -1 and ch == '(':
                ans += 2
                cnt = 0
            if cnt == 1 and ch == '(':
                ans += 1
                cnt = 0
            elif cnt == -2:
                ans += 1
                cnt = 0

            if ch == '(':
                cnt += 2
            else:
                cnt -= 1

        if cnt == -1:
            ans += 2
        elif cnt == -2:
            ans += 1
        else:
            ans += cnt

        return ans  # 错误


class Solution:
    def minInsertions(self, s: str) -> int:
        ans = 0
        cnt = 0

        for ch in s:
            if ch == '(':
                cnt += 2
            else:
                if cnt == 0:
                    ans += 1   
                    cnt = 1   
                else:
                    cnt -= 1

        ans += cnt
        return ans  # 错误



class Solution:
    def minInsertions(self, s: str) -> int:
        ans = cnt = 0

        for ch in s:
            if cnt > 0 and cnt % 2 == 1 and ch == '(':
                ans += 1
                cnt -= 1
            elif cnt == -1 and ch == '(':
                ans += 2
                cnt = 0
            elif cnt == -2:
                ans += 1
                cnt = 0

            if ch == '(':
                cnt += 2
            else:
                cnt -= 1

        if cnt == -1:
            ans += 2
        elif cnt == -2:
            ans += 1
        else:
            ans += cnt

        return ans


class Solution:
    def minInsertions(self, s: str) -> int:
        ans = 0
        cnt = 0

        for ch in s:
            if ch == '(':
                if cnt % 2 == 1:
                    ans += 1
                    cnt -= 1
                cnt += 2
            else:
                if cnt == 0:
                    ans += 1
                    cnt = 1
                else:
                    cnt -= 1

        ans += cnt
        return ans



