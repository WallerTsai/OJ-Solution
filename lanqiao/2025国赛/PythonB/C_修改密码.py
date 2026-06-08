import sys
# sys.setrecursionlimit(1_000_000_000)

# input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

# data = sys.stdin.read().strip().split()
# it = iter(data)

out = sys.stdout.write         


def solve():
    s = input()
    if not s:
        return

    a = sum(1 for ch in s if ch.isupper())
    b = sum(1 for ch in s if ch.islower())
    c = sum(1 for ch in s if ch.isdigit())

    num1 = s.count('O')
    num2 = s.count('o')
    num3 = s.count('0')
    
    if (a > 0) + (b > 0) + (c > 0) == 3:
        out("0\n")
        return

    ans = 0
    if a == 0:
        if num2 == 0 and num3 == 0:
            out("-1\n")
            return
        if num2 > num3:
            num2 -= 1; b -= 1
        else:
            num3 -= 1; c -= 1
        num1 += 1; a += 1; ans += 1

    if b == 0:
        if num1 == 0 and num3 == 0:
            out("-1\n")
            return
        if num1 > num3:
            num1 -= 1; a -= 1
        else:
            num3 -= 1; c -= 1
        num2 += 1; b += 1; ans += 1

    if c == 0:
        if num1 == 0 and num2 == 0:
            out("-1\n")
            return
        if num1 > num2:
            num1 -= 1; a -= 1
        else:
            num2 -= 1; b -= 1
        num3 += 1; c += 1; ans += 1
    if (a > 0) + (b > 0) + (c > 0) == 3:
        out(f"{ans}\n")
    else:
        out("-1\n")

def main():
    n = ii()
    for _ in range(n):
        solve()


if __name__ == "__main__":
    main()



