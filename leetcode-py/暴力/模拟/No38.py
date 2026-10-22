class Solution:
    # 迭代
    def countAndSay(self, n: int) -> str:
        RLE_string = '1'

        for _ in range(1,n):
            count = 1
            theNum = RLE_string[0]
            next_string = ""
            for j in range(1,len(RLE_string)):
                if RLE_string[j] == theNum:
                    count += 1
                else:
                    next_string += str(count) + theNum
                    theNum = RLE_string[j]
                    count = 1
            next_string += str(count) + theNum  # 处理残留

            RLE_string = next_string

        return RLE_string
                

class Solution:
    # 递归
    def countAndSay(self, n: int) -> str:
        if n == 1:
            return '1'
        
        next_string = self.countAndSay(n-1)

        count = 1
        theNum = next_string[0]
        res = ""
        for i in range(1,len(next_string)):
            if next_string[i] == theNum:
                count += 1
            else:
                res += str(count) + theNum
                theNum = next_string[i]
                count = 1
        res += str(count) + theNum

        return res
