import sys
# sys.setrecursionlimit(1_000_000_000)

input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

# data = sys.stdin.read().strip().split()
# it = iter(data)

out = sys.stdout.write         


def main():
    n = 2025
    MOD = 10 ** 9 + 7

    f = [0] * 20
    f[0] = 1
    f[1] = 2
    for i in range(2, 20):
        f[i] = (f[i - 1] + f[i - 2]) % MOD

    res = 1
    for k in range(1, n + 1, 2):
        l = 0
        cur = k
        while cur <= n:
            l += 1
            cur *= 2

        res = (res * f[l]) % MOD

    out(str(res))

if __name__ == "__main__":
    main()



