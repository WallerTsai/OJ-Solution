from typing import List


class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        ans = []
        for i in range(1, 10):
            x = i
            for j in range(i + 1, 10):
                if x > high:
                    break
                if x >= low:
                    ans.append(x)
                x = x * 10 + j

        ans.sort()
        return ans  # 犯了一个基础错误！
    

class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        ans = []
        for i in range(1, 10):
            x = i
            for j in range(i + 1, 10):
                x = x * 10 + j
                if x > high:
                    break
                if x >= low:
                    ans.append(x)

        ans.sort()
        return ans


# 灵神
DIGITS = "123456789"
class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        ans = []
        # 枚举 DIGITS 的子串（先枚举子串长度，再枚举子串位置）
        for length in range(len(str(low)), len(str(high)) + 1):
            for r in range(length, len(DIGITS) + 1):
                x = int(DIGITS[r - length: r])
                if low <= x <= high:
                    ans.append(x)
        return ans




class Solution:
    # 灵神
    # 数字滑窗
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        ans = []
        x0 = 12  # 第一个窗口
        pow10 = 10
        length = 2  # 窗口长度，同时也是第一个窗口的个位数字
        while x0 <= high:
            pow10 *= 10
            x = x0
            for i in range(length, 10):
                if x > high:
                    return ans
                if x >= low:
                    ans.append(x)
                # 窗口向右滑动，i+1 进入窗口，i+1-length 离开窗口
                x = x * 10 + i + 1 - (i + 1 - length) * pow10
            length += 1
            x0 = x0 * 10 + length
        return ans