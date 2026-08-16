from bisect import bisect_left
from functools import cache
from math import inf


class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        requests = [x for x in requests if x != start]
        if not requests:          
            return 0

        left, right = list(), list()
        for x in requests:
            if x < start:
                left.append(x)
            else:
                right.append(x)

        left.sort(reverse=True)
        right.sort()

        left_len = len(left)
        right_len = len(right)
        left_sum = sum(left)
        right_sum = sum(right)

        ans = inf

        if left_len > 0:
            # 先左后右
            # 左侧惩罚: 每个左侧楼层 x 等待 start - x 秒
            # 右侧惩罚: 先到最左 the_left，再到右侧 y，等待 (start-the_left)+(y-the_left)
            the_left = left[-1]
            total = left_len * start - left_sum + right_len * (start - 2 * the_left) + right_sum
            ans = min(ans, total)

        if right_len > 0:
            # 先右后左
            # 右侧惩罚: 每个右侧楼层 y 等待 y - start 秒
            # 左侧惩罚: 先到最右 the_right，再到左侧 x，等待 (the_right-start)+(the_right-x)
            the_right = right[-1]
            total = right_sum - right_len * start + left_len * (2 * the_right - start) - left_sum
            ans = min(ans, total)

        return ans  # 错误



# 分析
# 当前电梯已经处理了区间[left, right] 的 情况
# 那么下一个可以是 left - 1, 以及 right + 1
# 同时电梯有两种状态：要么在left，要么在right
# 定义
# dp(left, right, is_right) 为处理完区间[left, right] 最后位于右（左）端点的最小惩罚值
# 子状态
# 情况 1：dp(left, right, is_right) -> dp(left - 1, right, is_right)
# ------- dp(left, right, at_right) -> dp(left - 1, right, at_left)
# ------- dp(left, right, at_left) -> dp(left - 1, right, at_left)
# 情况 2：dp(left, right, is_right) -> dp(left, right + 1, is_right)
# ------- dp(left, right, at_right) -> dp(left, right + 1, at_right)
# ------- dp(left, right, at_left) -> dp(left, right + 1, at_right)
# 起点：
# idx: start 在数组的位置
#  dp(idx， idx) = 0
# 终点：
# dp(0, n - 1)
    
class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        li = requests + [start, -1, n]  # -1, n 为哨兵
        li.sort()
        n = len(li)
        idx = bisect_left(li, start)
        dp = [[[inf, inf] for _ in range(n)] for _ in range(idx + 1)]
        dp[idx][idx] = [0, 0]

        for i in range(idx, 0, -1):
            for j in range(idx, n - 1):
                remain = n - 3 - (j - i)
                dp[i - 1][j][0] = min(dp[i][j][0] + (li[i] - li[i - 1]) * remain, dp[i][j][1] + (li[j] - li[i -1]) * remain)
                dp[i][j + 1][1] = min(dp[i][j][0] + (li[j + 1] - li[i]) * remain, dp[i][j][1] + (li[j + 1] - li[j]) * remain)

        return min(dp[1][n - 2])



class Solution:
    # 灵神
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        requests += [start, -1, n]  # 插入 start 和两个哨兵
        requests.sort()
        m = len(requests)

        # 已处理完 requests 的子数组 [i, j]
        # is_right=False 表示电梯在 requests[i]
        # is_right=True  表示电梯在 requests[j]
        @cache  # 缓存装饰器，避免重复计算 dfs（一行代码实现记忆化）
        def dfs(i: int, j: int, is_right: bool) -> int:
            if i == 0 or j == m - 1:  # 出界
                return inf
            if i == 1 and j == m - 2:  # 已处理完所有请求
                return 0
            x = requests[j if is_right else i]
            remain = m - 3 - j + i
            return min(dfs(i - 1, j, False) + (x - requests[i - 1]) * remain,  # 往左
                       dfs(i, j + 1, True) + (requests[j + 1] - x) * remain)  # 往右

        i = bisect_left(requests, start)
        ans = dfs(i, i, False)  # 这里 False 和 True 是一样的
        dfs.cache_clear()  # 避免超出内存限制
        return ans

class Solution:
    # 灵神
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        requests += [start, -1, n]  # 插入 start 和两个哨兵
        requests.sort()
        m = len(requests)
        idx = bisect_left(requests, start)
        f = [[[inf, inf] for _ in range(m)] for _ in range(idx + 1)]
        for i in range(1, idx + 1):
            for j in range(m - 2, idx - 1, -1):
                if i == 1 and j == m - 2:
                    f[i][j][0] = f[i][j][1] = 0
                    continue
                remain = m - 3 - j + i
                f[i][j][0] = min(f[i - 1][j][0] + (requests[i] - requests[i - 1]) * remain,  # 往左
                                 f[i][j + 1][1] + (requests[j + 1] - requests[i]) * remain)  # 往右
                f[i][j][1] = min(f[i - 1][j][0] + (requests[j] - requests[i - 1]) * remain,  # 往左
                                 f[i][j + 1][1] + (requests[j + 1] - requests[j]) * remain)  # 往右
        return f[idx][idx][0]