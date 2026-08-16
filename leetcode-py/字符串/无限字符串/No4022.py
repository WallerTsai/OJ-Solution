class Solution:
    def kthDigit(self, k: int) -> int:
        if k <= 9:
            return k
        
        # k -= 9
        d = 1
        while True:
            # 所有长度为 d 的数字总共有 9 * 10^(d - 1) 个
            # 来源：位数为 d, 最大值：10 ** d - 1, 最小值 10 ** (d - 1) 相减得 9 * 10^(d - 1)
            temp = 9 * pow(10, d - 1) * d
            if k <= temp:
                break
            k -= temp
            d += 1

        k -= 1
        idx = k // d  # 第几个数字
        pos = k % d   # 那一数字的第几位

        start_block = 10 ** (d - 2) # 对应最小数字 // 10
        d, v = divmod(idx, 10)
        block = start_block + d
        s = ''
        if block % 2:
            s =  str(block * 10 + 9 - v)
        else:
            s = str(block * 10 + v)

        return int(s[pos])


class Solution:
    def kthDigit(self, k: int) -> int:
        length = 1      
        count = 9       

        # 跳过所有位数小于 length 的数字占用的总位数
        while k > count * length:
            k -= count * length # 一位：9个，两位90个，三位900个……
            length += 1
            count *= 10

        k -= 1                     # 转为 0-based
        index = k // length        # 目标数字是该位数区间内的第几个（0-based）
        offset = k % length        # 目标位在数字内的下标

        #  处理 1 位数的特殊情况
        if length == 1:
            num = index + 1        
            return int(str(num)[offset])

        # 计算目标数字所在的块号
        start_num = 10 ** (length - 1)          # 当前位数的最小数字，如 100
        start_block = start_num // 10           # 最小数字所在的块号，如 10

        block_offset = index // 10              # 跨过的完整块数
        within_pos = index % 10                 # 在块内的位置（0~9）

        block = start_block + block_offset      # 实际块号

        if block % 2 == 0:                      # 偶数块：递增
            num = 10 * block + within_pos
        else:                                   # 奇数块：递减
            num = 10 * block + 9 - within_pos

        return int(str(num)[offset])