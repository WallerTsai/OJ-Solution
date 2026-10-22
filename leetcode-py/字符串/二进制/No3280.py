class Solution:
    def convertDateToBinary(self, date: str) -> str:
        the_list = date.split("-")
        for i in range(len(the_list)):
            the_list[i] = bin(int(the_list[i]))[2:]
        return "-".join(the_list)

class Solution:
# 作者：灵茶山艾府
    def convertDateToBinary(self, date: str) -> str:
        return '-'.join(bin(int(s))[2:] for s in date.split('-'))



