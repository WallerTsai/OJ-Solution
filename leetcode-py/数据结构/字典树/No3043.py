from typing import List


class Node:
    __slots__ = 'son', 'end'

    def __init__(self):
        self.son = {}
        self.end = False

class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        root = Node()
        for x in arr1:
            cur = root
            for ch in str(x):
                if ch not in cur.son:
                    cur.son[ch] = Node()
                cur = cur.son[ch]
            cur.end = True

        ans = 0
        for x in arr2:
            cur = root
            cnt = 0
            for ch in str(x):
                if ch not in cur.son:
                    break
                cur = cur.son[ch]
                cnt += 1
            ans = max(ans, cnt)

        return ans