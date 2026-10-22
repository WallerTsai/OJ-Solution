#不使用strip(),int()


class Solution:
    #创建映射表
    def char_to_digit(self,c:str) -> int:
        dict_map = {
            "0":0,
            "1":1,
            "2":2,
            "3":3,
            "4":4,
            "5":5,
            "6":6,
            "7":7,
            "8":8,
            "9":9
        }
        return dict_map[c]

    def myAtoi(self, s: str) -> int:
        if not s:
            return 0
        
        i,lenth,flat =0,len(s),1
        int_max,int_min= 2**31-1,-2**31
        num = 0

        while s[i]==" ":
            i +=1
            if i >= lenth:
                return 0
            
        if s[i] =="-":
            flat = -1

        if s[i] in "+-":
            i += 1

        for j in s[i:lenth]:
            if "0" <= j <= "9":
                num = num * 10 + self.char_to_digit(j)
                #巧妙解决0在前问题
            else:
                break
        
        num = flat*num

        if num >= int_max :
            return int_max
        elif num <= int_min:
            return int_min
        else:
            return num

