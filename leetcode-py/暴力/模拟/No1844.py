class Solution:
    def replaceDigits(self, s: str) -> str:
        t = list(s)
        for i in range(1, len(t), 2):
            t[i] = chr(ord(t[i - 1]) + int(t[i]))
        return ''.join(t)