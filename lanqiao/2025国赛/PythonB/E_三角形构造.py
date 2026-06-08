
# a = x, b = y, c = x | y
# 1 <= y <= x

# b <= a <= c

# a + b > c => x + y > x | y

# 一个经典的算术位运算公式： x + y = (x | y) + (x & y)
# 代入
# 得
# x & y > 0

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
    x = ii()

    bin_x = bin(x)[2:]
    cnt_0 = bin_x.count("0")

    count = (1 << cnt_0) - 1

    ans = x - count

    out(str(ans))





if __name__ == "__main__":
    main()

