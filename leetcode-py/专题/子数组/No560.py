# 问题：统计和为 k 的子数组个数

# 思路1: 滑动窗口
# 因为 滑动窗口必须满足单调性，那数组中的元素必须满足 值>=0

# 思路2：前缀和 + 哈希表
# 因为是连续子数组的问题，可以使用前缀和来处理
# 
# 设 i < j, nums 为原数组，pre 为 nums 的前缀和数组 
# if sum(nums[i, j]) = k
# => pre[j] - pre[i] = k
#
# 后式 可以使用 哈希表来优化

from collections import defaultdict
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ans = pre_sum = 0
        cnt = defaultdict(int)
        cnt[0] = 1
        for x in nums:
            pre_sum += x
            ans += cnt[pre_sum - k]
            cnt[pre_sum] += 1
        return ans