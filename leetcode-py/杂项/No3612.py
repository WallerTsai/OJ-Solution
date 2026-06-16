class Solution:
    def processStr(self, s: str) -> str:
        res = []
        for ch in s:
            if ch == "*":
                if not res:
                    continue
                res.pop()
            elif ch == "#":
                res.extend(res)
            elif ch == "%":
                res = res[::-1]
            else:
                res.append(ch)

        return "".join(res)