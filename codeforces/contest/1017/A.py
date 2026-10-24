import sys


input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

out = sys.stdout.write

def main():
    n = ii()
    a, b, c, d = mii()
    total = a + b + c + d

    ans = 1
    for _ in range(n - 1):
        a, b, c, d = mii()
        if a + b + c + d > total:
            ans += 1

    out(str(ans)) 

if __name__ == "__main__":
    main()