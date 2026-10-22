from collections import deque
from itertools import zip_longest


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        if len(word1) > len(word2):
            length = len(word2)
        else:
            length = len(word1)

        res = ""
        i = 0
        while i < length:
            res = res + word1[i] + word2[i]
            i += 1

        if length == len(word2):
            res += word1[i:]
        else:
            res += word2[i:]
        return res

class Solution:
    # 作者：灵茶山艾府
    # 库函数
    def mergeAlternately(self, word1: str, word2: str) -> str:
        return "".join(c for z in zip_longest(word1, word2) for c in z if c)

class Solution:
    # 作者：听听
    def mergeAlternately(self, word1: str, word2: str) -> str:
        a, b = deque(word1), deque(word2)
        res = ""
        while a and b:
            res += a.popleft()
            res += b.popleft()
        res += "".join(a)+"".join(b)
        return res

class Solution:
    # 作者：_G_
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1, n2 = len(word1), len(word2)
        return ''.join(sum([[x, y] for x, y in zip(word1, word2)], [])) + (word1[n2:] if n1 > n2 else word2[n1:])

