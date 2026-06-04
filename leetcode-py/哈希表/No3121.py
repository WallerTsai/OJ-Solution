from string import ascii_lowercase


class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        low = {}
        upper = {}
        ans = 0
        for i, ch in enumerate(word):
            if ch.islower():
                low[ch] = i
            elif ch.isupper():
                if ch not in upper:
                    upper[ch] = i

        for ch in ascii_lowercase:
            if ch in low and ch.upper() in upper and low[ch] < upper[ch.upper()]:
                ans += 1
        return ans