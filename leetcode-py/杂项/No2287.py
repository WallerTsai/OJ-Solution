from collections import Counter


class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        cnt_s = Counter(s)
        cnt_t = Counter(target)
        return min(cnt_s[ch] // num for ch, num in cnt_t.items())


