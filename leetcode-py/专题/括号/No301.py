from typing import List


class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        n = len(s)

        left_remove = 0      
        right_remove = 0     
        cnt = 0
        total_left = total_right = 0

        for ch in s:
            if ch == '(':
                cnt += 1
                total_left += 1
            elif ch == ')':
                total_right += 1
                if cnt == 0:
                    right_remove += 1
                else:
                    cnt -= 1

        left_remove = cnt

        max_left = total_left - left_remove    
        max_right = total_right - right_remove   

        ans = set()
        temp = []

        def dfs(i: int, l: int, r: int):
            if l < r or l > max_left or r > max_right:
                return

            if i == n:
                if l == max_left and r == max_right:
                    ans.add(''.join(temp))
                return

            ch = s[i]

            if ch != '('and ch != ')':
                # 必选
                temp.append(ch)
                dfs(i + 1, l, r)
                temp.pop()
                return

            # 不选
            dfs(i + 1, l, r)

            # 选
            if ch == '(':
                l += 1
            elif ch == ')':
                r += 1
            temp.append(ch)
            dfs(i + 1, l, r)
            temp.pop()

        dfs(0, 0, 0)
        return list(ans)


class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        n = len(s)

        valid_right = 0
        cnt = 0
        for ch in s:
            if ch == "(":
                cnt += 1
            elif ch == ")":
                cnt -= 1
                if cnt >= 0:
                    valid_right += 1
                else:
                    cnt = 0
        valid_num = valid_right

        res = set()
        path = []
        def dfs(i: int, cnt: int, cnt_left: int, cnt_right: int):
            if cnt < 0:
                return 
            
            if n - i + 1 < 2 * valid_num - cnt_left - cnt_right:
                return 

            if i == n:
                if cnt == 0 and cnt_left == cnt_right == valid_right:
                    res.add("".join(path))
                return

            if s[i] == "(":
                if cnt_left < valid_num:
                    path.append(s[i])
                    dfs(i + 1, cnt + 1, cnt_left + 1, cnt_right)
                    path.pop()
            elif s[i] == ")":
                if cnt_right < valid_num:
                    path.append(s[i])
                    dfs(i + 1, cnt - 1, cnt_left, cnt_right + 1)
                    path.pop()
            else:
                # 非括号，不允许不选
                path.append(s[i])
                dfs(i + 1, cnt, cnt_left, cnt_right)
                path.pop()
                return   
            
            dfs(i + 1, cnt, cnt_left, cnt_right)   

    
        dfs(0, 0, 0, 0)
        return list(res)

