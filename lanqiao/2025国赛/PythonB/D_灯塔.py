import sys
sys.setrecursionlimit(200_000)
from collections import defaultdict

input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

# data = sys.stdin.read().strip().split()
# it = iter(data)

out = sys.stdout.write         


def main():
    n, m = mii()
    li = lii()
    v = [False] * (n + 1)
    for x in li:
        v[x] = True

    dp = [0] * (n + 1)

    if v[1]:
        dp[1] = 1

    for i in range(2, n + 1):
        if v[i]:
            dp[i] = max(dp[i - 1], dp[i - 2] + 1)
        else:
            dp[i] = dp[i - 1]

    out(str(dp[-1]))

if __name__ == "__main__":
    main()



