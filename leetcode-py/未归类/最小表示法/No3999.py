from typing import List


def smallestRepresentation(s: str) -> str:
    # 返回 s 的字典序最小的循环同构串
    # 时间复杂度 O(|s|)
    n = len(s)
    s += s

    i, j = 0, 1
    while j < n:
        k = 0
        while k < n and s[i + k] == s[j + k]:
            k += 1
        
        if k >= n:  # 找到
            break

        if s[i + k] < s[j + k]: # 跳跃
            j += k + 1
        else:
            i, j = j, max(j, i + k) + 1   # 跳跃

    return s[i: i + n]


class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        vis = set()

        for word in words:
            min_s = [''] * len(word)

            even = smallestRepresentation(word[::2])
            for i, ch in enumerate(even):
                min_s[i * 2] = ch

            odd = smallestRepresentation(word[1::2])
            for i, ch in enumerate(odd):
                min_s[i * 2 + 1] = ch

            vis.add(''.join(min_s))

        return len(vis)