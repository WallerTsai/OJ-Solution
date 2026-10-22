from collections import defaultdict

class Solution:
    # 双指针 + 不定长滑动窗口 + defaultdict数据结构
    def characterReplacement(self, s: str, k: int) -> int:
        res = left = 0
        cnt = defaultdict(int)
        for right,c in enumerate(s):

            cnt[c] += 1
            
            max_letter = max(cnt,key=lambda k: cnt[k])

            while right - left + 1 - cnt[max_letter] > k:
                cnt[s[left]] -= 1
                left += 1
                # 更新出现最大次数字符
                max_letter = max(cnt,key=lambda k: cnt[k])

            res = max(res,right - left + 1)
        
        return res  # 463ms 慢

class Solution:
    # 双指针 + 只变大定长滑动窗口 + defaultdict数据结构
    # 窗口大小没必要变小,优化掉窗口变小的循环
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        cnt = defaultdict(int)
        for right,c in enumerate(s):

            cnt[c] += 1
            
            max_letter = max(cnt,key=lambda k: cnt[k])

            if right - left + 1 - cnt[max_letter] > k:
                cnt[s[left]] -= 1
                left += 1
                
        return right-left+1  # 276ms

class Solution:
    # 双指针 + 只变大定长滑动窗口 + defaultdict数据结构
    # 窗口大小没必要变小,优化掉窗口变小的循环
    # 优化某个变量
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_freq = 0
        cnt = defaultdict(int)
        for right,c in enumerate(s):

            cnt[c] += 1
            
            max_freq = max(max_freq,cnt[c])

            if right - left + 1 - max_freq > k:
                cnt[s[left]] -= 1
                left += 1
                
        return right-left+1 # 83ms
class Solution:
    # 不导包,见字母则想到ASCII表
    # 其他语言可以用这个实现数据结构
    def characterReplacement(self, s: str, k: int) -> int:
        
        left = right = 0
        n = len(s)
        num = [0] * 26
        maxn = 0
        while right < n:
            idx = ord(s[right]) - ord('A')
            num[idx] += 1
            maxn = max(maxn,num[idx])
            if right - left + 1 - maxn > k:
                num[ord(s[left])-ord('A')] -= 1
                left += 1
            right += 1
        return right - left 
    
