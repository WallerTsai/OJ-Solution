from collections import defaultdict
import sys
sys.setrecursionlimit(200_000)

input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

# data = sys.stdin.read().strip().split()
# it = iter(data)

out = sys.stdout.write         


def main():
    n = ii()

    happy = [0] * (n + 1)
    for i in range(1, n + 1):
        happy[i] = ii()

    has_boss = [False] * (n + 1)
    cnt = defaultdict(list)
    for _ in range(n - 1):
        a, b = mii()
        cnt[b].append(a)
        has_boss[a] = True

    root = 1
    for i in range(1, n + 1):
        if not has_boss[i]:
            root = i
            break

    dp = [[0, 0] for _ in range(n + 1)]

    def dfs(u):
        dp[u][1] = happy[u]

        for v in cnt[u]:
            dfs(v)
            dp[u][0] += max(dp[v][0], dp[v][1])
            dp[u][1] += dp[v][0]

    dfs(root)

    out(str(max(dp[root])) + "\n")



if __name__ == "__main__":
    main()



