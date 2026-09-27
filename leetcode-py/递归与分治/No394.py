# 类似的思路参考 No1190


class Solution:
    # 栈
    def decodeString(self, s: str) -> str:
        st = []
        t = ''
        count = 0

        for ch in s:
            if ch == '[':
                st.append((t, count))
                count, t = 0, ''
            elif ch == ']':
                # e.g. st = [("ab", 2)], t = "cd"  => count = 0, t = "abcdcd"
                _t, _count = st.pop()
                t = _t + _count * t
            elif ch.isdigit():
                # e.g. s = '32' => count = int('3') * 10 + int('2')
                count = count * 10 + int(ch)
            else:
                t += ch

        return t





        