# 注意 这是**子序列**！

# 遍历源串
# 定义 dp[i][0] 表示未使用替换操作时，用 s 的前缀 s[0: i] 匹配到达的最小下标
# 定义 dp[i][1] 表示使用替换操作时，用 s 的前缀 s[0: i] 匹配到达的最小下标

# dp[i][0] = t.find(s[i], dp[i - 1][0])
# dp[i][1] = min(t.find(s[i], dp[i - 1][1]), dp[i - 1][0] + 1)

# 其中 t.find(x, i) 表示在t下标 >= i 处 找到第一个 字符 x

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        i = j = -1
        for ch in s:
            nx_j = t.find(ch, j + 1)
            j = min(nx_j if nx_j != -1 else m, i + 1)

            nx_i = t.find(ch, i + 1)
            i = nx_i if nx_i != -1 else m

            if j == m:
                return False

        return True


# 遍历母串

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        i = j = 0
        for ch in t:
            j = max(i + 1, j + 1 if j < n and ch == s[j] else j)
            i = i + 1 if i < n and ch == s[i] else i

            if j == n:
                return True

        return False