from collections import Counter


class Solution:
    def minimumPushes(self, word: str) -> int:
        cnt = Counter(word)
        li = sorted(cnt.values(), reverse=True)
        return sum(x * (i // 8  + 1) for i, x in enumerate(li))
