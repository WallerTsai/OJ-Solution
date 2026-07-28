from collections import Counter


class Solution:
    def smallestPalindrome(self, s: str) -> str:
        cnt = Counter(s)
        temp = ''
        res = ''
        for ch, val in sorted(cnt.items()):
            res += ch * (val // 2)
            if val % 2:
                temp = ch
        return res + temp + res[::-1]


class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n = len(s)
        t = sorted(s[:n // 2])

        ans = ''.join(t)
        if n % 2:
            ans += s[n // 2]
        return ans + ''.join(reversed(t))