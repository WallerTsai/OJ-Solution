class Solution:
    # 灵神
    def flipLights(self, n: int, presses: int) -> int:
        # 4 种变化的周期分别是 1, 2, 2, 3
        # 公共周期就是 lcm = 6

        mask = (1 << min(n, 6)) - 1
        op = (0b111111 & mask, 0b101010 & mask, 0b010101 & mask, 0b001001 & mask)

        _set = set()
        for i in range(1 << 4):
            k = i.bit_count()
            if k > presses:
                continue
            if (presses - k) % 2:
                continue

            s = 0
            for j, x in enumerate(op):
                if i >> j & 1:
                    s ^= x
            _set.add(s)

        return len(_set)


class Solution:
    # https://leetcode.cn/problems/bulb-switcher-ii/solutions/1823710/deng-pao-kai-guan-ii-by-leetcode-solutio-he7o/comments/1753877/
    def flipLights(self, n: int, presses: int) -> int:
        # presses == 0
        if presses == 0:
            return 1

        # 只有 1 个灯泡
        if n == 1:
            return 2

        # 只有 2 个灯泡
        if n == 2:
            return 3 if presses == 1 else 4

        # n >= 3
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8

    