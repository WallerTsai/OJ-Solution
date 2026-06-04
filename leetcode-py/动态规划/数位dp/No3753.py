
from functools import cache


def digitDP(low: int, high: int, target: int) -> int:
    # 灵神模板
    low_s = list(map(int, str(low)))  # 避免在 dfs 中频繁调用 int()
    high_s = list(map(int, str(high)))
    n = len(high_s)
    diff_lh = n - len(low_s)

    @cache
    def dfs(i: int, cnt0: int, limit_low: bool, limit_high: bool) -> int:
        if cnt0 > target:
            return 0  # 不合法
        if i == n:
            return 1 if cnt0 == target else 0

        lo = low_s[i - diff_lh] if limit_low and i >= diff_lh else 0
        hi = high_s[i] if limit_high else 9

        res = 0
        d = lo
        # 通过 limit_low 和 i 可以判断能否不填数字，无需 is_num 参数
        # 如果前导零不影响答案，去掉这个 if block
        if limit_low and i < diff_lh:
            # 不填数字，上界不受约束
            res = dfs(i + 1, cnt0, True, False)
            d = 1
        for d in range(d, hi + 1):
            res += dfs(i + 1,
                       cnt0 + (1 if d == 0 else 0),  # 统计 0 的个数
                       limit_low and d == lo,
                       limit_high and d == hi)

        # res %= MOD
        return res

    return dfs(0, 0, True, True)

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        # 底值未解决

        def digitDP(low, high) -> int:
            if high_s < 100:
                return 0
            low_s = list(map(int, str(low)))
            high_s = list(map(int, str(high_s)))
            n = len(high_s)
            diff_lh = n - len(low_s)

            @cache
            def dfs(i, cnt, p2, p1, limit_low: bool, limit_high: bool):
                if i == n:
                    return cnt
                
                lo = low_s[i - diff_lh] if limit_low and i >= diff_lh else 0
                hi = high_s[i] if limit_high else 9

                res = 0
                for d in range(lo, hi + 1):
                    if p1 == -1:
                        if d == 0:
                            res += dfs(i + 1, 0, -1, -1, limit_low and (d == lo), limit_high and (d == hi))
                        else:
                            res += dfs(i + 1, 0, -1, d, limit_low and (d == lo), limit_high and (d == hi))
                    elif p2 == -1:
                        res += dfs(i + 1, 0, p1, d, limit_low and (d == lo), limit_high and (d == hi))
                    else:
                        temp = 0
                        if p1 > p2 and p1 > d:
                            temp = 1
                        elif p1 < p2 and p1 < d:
                            temp = 1
                        res += dfs(i + 1, cnt + temp, p1, d, limit_low and (d == lo), limit_high and (d == hi))
                return res

            return dfs(0, 0, -1, -1, True, True)
        
        return digitDP(num1 - 1, num2)

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        # 底值未解决
        # 利用
        def digitDP(high) -> int:
            if high < 100:
                return 0
            high = list(map(int, str(high)))
            lenght = len(high)

            @cache
            def dfs(i, cnt, p2, p1, limit_low: bool, limit_high: bool):
                if i == lenght:
                    return cnt
                
                lo = 0
                hi = high[i] if limit_high else 9

                res = 0
                for d in range(lo, hi + 1):
                    if p1 == -1:
                        if d == 0:
                            res += dfs(i + 1, 0, -1, -1, False, limit_high and (d == hi))
                        else:
                            res += dfs(i + 1, 0, -1, d, False, limit_high and (d == hi))
                    elif p2 == -1:
                        res += dfs(i + 1, 0, p1, d, False, limit_high and (d == hi))
                    else:
                        temp = 0
                        if p1 > p2 and p1 > d:
                            temp = 1
                        elif p1 < p2 and p1 < d:
                            temp = 1
                        res += dfs(i + 1, cnt + temp, p1, d, False, limit_high and (d == hi))
                return res

            return dfs(0, 0, -1, -1, True, True)
        
        return digitDP(num2) - digitDP(num1 - 1)
    
class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:

        def digitDP(low, high) -> int:
            if high < 100:
                return 0
            low_s = list(map(int, str(low)))
            high_s = list(map(int, str(high)))
            n = len(high_s)
            diff_lh = n - len(low_s)

            @cache
            def dfs(i, cnt, p2, p1, limit_low: bool, limit_high: bool):
                if i == n:
                    return cnt
                
                lo = low_s[i - diff_lh] if limit_low and i >= diff_lh else 0
                hi = high_s[i] if limit_high else 9

                res = 0
                for d in range(lo, hi + 1):
                    if p1 == -1:
                        if d == 0:
                            res += dfs(i + 1, 0, -1, -1, limit_low and (d == lo), limit_high and (d == hi))
                        else:
                            res += dfs(i + 1, 0, -1, d, limit_low and (d == lo), limit_high and (d == hi))
                    elif p2 == -1:
                        res += dfs(i + 1, 0, p1, d, limit_low and (d == lo), limit_high and (d == hi))
                    else:
                        temp = 0
                        if p1 > p2 and p1 > d:
                            temp = 1
                        elif p1 < p2 and p1 < d:
                            temp = 1
                        res += dfs(i + 1, cnt + temp, p1, d, limit_low and (d == lo), limit_high and (d == hi))
                return res

            return dfs(0, 0, -1, -1, True, True)
        
        return digitDP(num1, num2)


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        l_s = list(map(int, str(num1)))
        h_s = list(map(int, str(num2)))
        n = len(h_s)
        diff = n - len(l_s)

        @cache
        def dfs(
                i: int, 
                cnt: int, 
                last_cmp: int, 
                last_digit: int, 
                limit_low: bool, 
                limit_high: bool
                ) -> int:
            
            if i == n: 
                return cnt
            
            lo = l_s[i - diff] if limit_low and i >= diff else 0
            hi = h_s[i] if limit_high else 9

            res = 0
            d = lo
            # if limit_low and i < diff:
            #     res = dfs(i + 1, cnt, last_cmp, 0, True, False)

            is_num = not limit_low or i > diff
            for d in range(d, hi + 1):
                nx_last_cmp = 0
                if d > last_digit:
                    nx_last_cmp = 1
                elif d < last_digit:
                    nx_last_cmp = -1

                nx_cnt = cnt
                if last_cmp * nx_last_cmp < 0:
                    nx_cnt += 1
                
                nx_limit_low = limit_low and d == lo
                nx_limit_high = limit_high and d == hi

                res += dfs(i + 1, nx_cnt, nx_last_cmp, d, nx_limit_low, nx_limit_high) if is_num \
                    else dfs(i + 1, cnt, 0, d, nx_limit_low, nx_limit_high)

            return res

        return dfs(0, 0, 0, 0, True, True)


