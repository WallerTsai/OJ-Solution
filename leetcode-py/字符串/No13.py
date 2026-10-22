# class Solution:
#     def romanToInt(self, s: str) -> int:
#         # 方法一:两指针
#         # 用temt暂时存取之前的值,如果当前的值比它大则置负
        
#         toint_dict = {
#             'I':1,
#             'V':5,
#             'X':10,
#             'L':50,
#             'C':100,
#             'D':500,
#             'M':1000,
#         }
#         sum,num,temt,lenth = 0,0,0,len(s)

#         for i in range(lenth):
#             num = toint_dict[s[i]]
#             if num > temt:
#                 temt = -temt
#             sum += temt
#             temt = num
#         sum += num
#         return sum
            
class Solution:
    def romanToInt(self, s: str) -> int:
        toint_dict = {'I' : 1, 
                     'IV': 4, 
                     'V' : 5, 
                     'IX': 9, 
                     'X' : 10, 
                     'XL': 40, 
                     'L' : 50, 
                     'XC': 90,  
                     'C' : 100, 
                     'CD': 400, 
                     'D' : 500, 
                     'CM': 900, 
                     'M' : 1000}
        i,sum,lenth = 0,0,len(s)
        #处理 第1个 到 倒数第2个 字符
        while i <=lenth-2: #注意范围是lenth-2
            temt_str = s[i:i+2]
            if temt_str in toint_dict:
                sum += toint_dict[temt_str]
                i += 2
            else:
                sum += toint_dict[s[i]]
                i += 1
        #处理最后一个字符
        #需要判断i的值
        if i == lenth-1:
            sum += toint_dict[s[i]]
        elif i == lenth: #这种情况是由于他和前一个字符组合起来了
            pass

        return sum