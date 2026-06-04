from bisect import bisect_left


class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        count = 0
        for ch in s:
            if ch.islower():
                count += 1
            else:
                count *= int(ch)

        for ch in reversed(s):
            k %= count

            if k == 0 and ch.islower():
                return ch

            if ch.islower():
                count -= 1
            else:
                count //= int(ch)


class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        cur = 0
        for c in s:
            pre = cur
            if c.isdigit():
                cur *= int(c)
                if cur >= k:
                    return self.decodeAtIndex(s, (k - 1) % pre + 1)
            else:
                cur += 1
                if cur == k:
                    return c
                

class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        li = []
        cur = 0
        for ch in s:
            if ch.islower():
                cur += 1
            else:
                cur *= int(ch)

            li.append((cur, ch))
            if cur > k:
                break
        
        pre_idx = len(li)
        while True:
            idx = bisect_left(li, k, key=lambda x: x[0], hi=pre_idx)
            cur, ch = li[idx]

            if ch.islower():
                return ch
            pre_idx = idx
            pre = li[idx - 1][0]
            k = (k - 1) % pre + 1



# --- gemini 测试 ---

import bisect
import time
import tracemalloc

class Solution:
    # 算法 1：官方 O(1) 空间逆向推导解法
    def decodeAtIndex_V1_Reverse(self, s: str, k: int) -> str:
        size = 0
        for char in s:
            if char.isdigit(): size *= int(char)
            else: size += 1
            
        for char in reversed(s):
            k %= size
            if k == 0 and char.isalpha(): return char
            if char.isdigit(): size //= int(char)
            else: size -= 1
        return ""

    # 算法 2：你的原版思路 - 纯递归解法
    def decodeAtIndex_V2_Recursive(self, s: str, k: int) -> str:
        cur = 0
        for c in s:
            pre = cur
            if c.isdigit():
                cur *= int(c)
                # 一旦当前长度超过 k，折叠 k 并直接重新开始递归
                if cur >= k:
                    return self.decodeAtIndex_V2_Recursive(s, (k - 1) % pre + 1)
            else:
                cur += 1
                if cur == k:
                    return c
        return ""

    # 算法 3：你的衍生思路 - 单列表状态 + 二分查找 (需 Python 3.10+)
    def decodeAtIndex_V3_OneList(self, s: str, k: int) -> str:
        states = []
        cur = 0
        for ch in s:
            if ch.isdigit(): cur *= int(ch)
            else: cur += 1
            states.append((cur, ch))
            if cur >= k: break
            
        while True:
            idx = bisect.bisect_left(states, k, key=lambda x: x[0])
            cur_len, ch = states[idx]
            if ch.isalpha(): return ch
            pre = states[idx - 1][0]
            k = (k - 1) % pre + 1


def run_benchmark():
    test_cases = [
        {"name": "常规用例", "s": "leet2code3", "k": 10},
        {"name": "嵌套极深用例", "s": "a2b3c4d5e6f7g8h9", "k": 100000},
        {"name": "长纯字母用例", "s": "abcdefghijklmnopqrstuvwxyz" * 4, "k": 100}
    ]

    sol = Solution()
    methods = [
        ("V1_官方逆向", sol.decodeAtIndex_V1_Reverse),
        ("V2_你的递归", sol.decodeAtIndex_V2_Recursive),
        ("V3_单列表二分", sol.decodeAtIndex_V3_OneList)
    ]

    print(f"{'测试用例':<12} | {'算法版本':<12} | {'耗时 (毫秒)':<10} | {'峰值内存 (Bytes)':<12} | {'结果'}")
    print("-" * 75)

    sol.decodeAtIndex_V1_Reverse("a2", 1)

    for case in test_cases:
        s, k, name = case["s"], case["k"], case["name"]
        
        for method_name, method in methods:
            iterations = 1000  # 增加迭代次数让时间差异更明显
            
            # 测试内存
            tracemalloc.start()
            method(s, k)
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            # 测试时间
            start_time = time.perf_counter()
            for _ in range(iterations):
                res = method(s, k)
            end_time = time.perf_counter()
            
            avg_time_ms = ((end_time - start_time) / iterations) * 1000

            print(f"{name:<12} | {method_name:<12} | {avg_time_ms:<12.5f} | {peak:<16} | {res}")
        print("-" * 75)

if __name__ == "__main__":
    run_benchmark()