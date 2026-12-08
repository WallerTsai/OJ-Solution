from collections import defaultdict

# 欧拉图：随便找一个点
# 半欧拉图：找那个 出度 = 入度 + 1 的点

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        for i, (u, v) in enumerate(pairs):
            g[u].append((v, i))
            in_degree[v] += 1
            out_degree[u] += 1

        start = -1
        for u in out_degree:
            in_ = in_degree[u]
            out_ = out_degree[u]

            if out_ == in_ + 1:
                start = u
                break

            start = u

        ans = []

        def dfs(x: int) -> None:
            while g[x]:
                y, i = g[x].pop()
                dfs(y)
                ans.append(pairs[i])

        dfs(start)
        ans.reverse()

        return ans


# 边版：每条边递归处理后，记这条边 ：本题
# 点版：每次调用退出前，记这个点 : No332