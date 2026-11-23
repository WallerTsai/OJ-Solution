class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            t = []
            for i in range(0, len(s), k):  # k 个一组
                total = sum(map(int, s[i: i + k]))  # 计算数字和
                t.append(str(total))
            s = ''.join(t)
        return s
