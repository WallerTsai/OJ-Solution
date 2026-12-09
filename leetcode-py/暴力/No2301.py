from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d = defaultdict(set)
        for x in mappings:
            d[x[0]].add(x[1])

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in d[sub[j]]:
                    break
                if j == m - 1:
                    return True

        return False