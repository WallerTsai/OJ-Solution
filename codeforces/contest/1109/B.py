import sys

input = lambda: sys.stdin.readline().rstrip()
ii = lambda: int(input())
mii = lambda: map(int, input().split())
lii = lambda: list(mii())

out = sys.stdout.write


def main():
    s = input() 
    n = len(s)

    flag = False
    for i in range(1, n // 2):
        if s[i] != s[i - 1]:
            flag = True
            break

    if not flag:
        out("Impossible\n")
        return

    for i in range(1, n):
        t = s[i:] + s[:i]
        if t != s and t == t[::-1]:
            out("1\n")
            return

    out("2\n")


if __name__ == "__main__":
    main()