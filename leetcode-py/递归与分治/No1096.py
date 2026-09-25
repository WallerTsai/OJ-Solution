class Solution:
    def braceExpansionII(self, expression: str) -> list[str]:
        n = len(expression)
        def dfs(i: int) -> set:
            res = set()

            cur = ''
            while i < n:
                ch = expression[i]
                if ch.islower():
                    cur += ch
                    i += 1
                elif ch == '{':
                    i += 1
                elif ch == ',':
                    res.add(cur)
                    cur = ''
                    i += 1
                elif ch == '}':
                    res.add(cur)
                    cur = ''
                    if i + 1 == n:
                        break
                    if expression[i + 1] == ',':
                        res.union(dfs(i + 2))
                    elif expression[i + 1] == '{':
                        le = dfs(i + 2)
                        temp = res.copy()
                        res.clear()
                        for ch1 in temp:
                            for ch2 in le:
                                res.add(ch1 + ch2)
                    break
            return res

        return list(dfs(0))         # 错误


    
class Solution:
    def braceExpansionII(self, expression: str) -> list[str]:
        n = len(expression)

        def dfs(i: int):
            res = set()          
            cur = {''}           

            while i < n:
                ch = expression[i]

                if ch.islower():
                    cur = {s + ch for s in cur}
                    i += 1

                elif ch == '{':
                    sub, i = dfs(i + 1)
                    cur = {a + b for a in cur for b in sub}
                    i += 1

                elif ch == ',':
                    res.update(cur)
                    cur = {''}
                    i += 1

                elif ch == '}':
                    break

            res.update(cur)
            return res, i

        ans, _ = dfs(0)
        return sorted(ans)
        




