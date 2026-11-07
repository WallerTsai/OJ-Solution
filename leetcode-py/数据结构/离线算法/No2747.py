from collections import defaultdict
from typing import List


class Solution:
    # 灵神
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda p: p[1])  # 按照 time 排序
        idx = sorted(range(len(queries)), key=lambda i: queries[i])
        cnt = [0] * (n + 1)  # 每个服务器收到了多少个请求
        not_receives = n  # 没有收到请求的服务器数目
        left = right = 0

        for qid in idx:
            q = queries[qid]
            # 进入窗口
            while right < len(logs) and logs[right][1] <= q:
                i = logs[right][0]
                if cnt[i] == 0:
                    not_receives -= 1
                cnt[i] += 1
                right += 1

            # 离开窗口
            while left < len(logs) and logs[left][1] < q - x:
                i = logs[left][0]
                cnt[i] -= 1
                if cnt[i] == 0:
                    not_receives += 1
                left += 1

            queries[qid] = not_receives

        return queries


class ServerCounter:
    def __init__(self, n: int, logs: list[list[int]], window: int):
        self.n = n

        events = defaultdict(list)
        last = 0
        for server_id, time in logs:
            events[time].append(server_id)
            last = max(last, time)

        self.servers = [n] * (last + window + 1)
        cnt = [0] * (n + 1)
        num = n

        for t in range(1, last + window + 1):
            for server_id in events[t - window - 1]:
                cnt[server_id] -= 1
                if cnt[server_id] == 0:
                    num += 1

            for server_id in events[t]:
                if cnt[server_id] == 0:
                    num -= 1
                cnt[server_id] += 1

            self.servers[t] = num

    def query(self, t: int) -> int:
        if t >= len(self.servers):
            return self.n

        return self.servers[t]

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        counter = ServerCounter(n, logs, x)
        return [counter.query(t) for t in queries]  # 超时




class ServerCounter:
    def __init__(self, n: int, logs: list[list[int]], window: int):
        self.n = n

        events = defaultdict(list)
        last = 0
        for server_id, time in logs:
            events[time].append(server_id)
            last = max(last, time)

        self.servers = [n] * (last + window + 1)
        cnt = [0] * (n + 1)
        num = n

        for t in range(1, last + window + 1):
            for server_id in events[t - window - 1]:
                cnt[server_id] -= 1
                if cnt[server_id] == 0:
                    num += 1

            for server_id in events[t]:
                if cnt[server_id] == 0:
                    num -= 1
                cnt[server_id] += 1

            self.servers[t] = num

    def query(self, t: int) -> int:
        if t >= len(self.servers):
            return self.n

        return self.servers[t]

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:

        events = defaultdict(list)
        last = 0
        for server_id, time in logs:
            events[time].append(server_id)
            last = max(last, time)

        servers = [n] * (last + x + 1)
        cnt = [0] * (n + 1)
        num = n

        for t in range(1, last + x + 1):
            # 用 get 读取，避免为无请求的时刻创建空列表。
            for server_id in events.get(t - x - 1, ()):
                cnt[server_id] -= 1
                if cnt[server_id] == 0:
                    num += 1

            for server_id in events.get(t, ()):
                if cnt[server_id] == 0:
                    num -= 1
                cnt[server_id] += 1

            servers[t] = num

        return [servers[t] if t < len(servers) else n for t in queries]