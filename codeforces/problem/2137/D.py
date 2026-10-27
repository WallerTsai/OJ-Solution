import sys

from collections import defaultdict

input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

# data = sys.stdin.read().strip().split()
# it = iter(data)

out = sys.stdout.write         

def main(n: int, li: list) -> list:
    pos = defaultdict(list)
    for i, x in enumerate(li):
        pos[x].append(i)

    res = [0] * n
    cur = 0

    for x in range(1, n + 1):
        cnt = len(pos[x])
        if cnt == 0: continue

        if cnt % x != 0:
            return [-1]

        # for i in range(cnt // x):
        #     cur += 1
        #     for j in range(x):
        #         res[pos[x][j]] = cur

        for i in range(0, cnt, x):
            cur += 1
            for j in range(i, i + x):
                res[pos[x][j]] = cur


    return res


if __name__ == "__main__":
    t = ii()
    for _ in range(t):
        n = ii()
        li = lii()
        res = main(n, li)
        out(' '.join(map(str, res)) + '\n')




