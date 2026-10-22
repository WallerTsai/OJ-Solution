class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        res = 0
        for i in range(4):
            res += min(num1%10,num2%10,num3%10) * 10 ** i
            num1 //= 10
            num2 //= 10
            num3 //= 10
        return res
    
class Solution:
# 作者：_G_
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        return int(''.join(min(c) for c in zip(str(num1).zfill(4), str(num2).zfill(4), str(num3).zfill(4))))

class Solution:
# 作者：cheturtle
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        num1=str(num1)
        num2=str(num2)
        num3=str(num3)
        if len(num1)<4:
            num1="0"*(4-len(num1))+num1
        if len(num2)<4:
            num2="0"*(4-len(num2))+num2
        if len(num3)<4:
            num3="0"*(4-len(num3))+num3
        ans=""
        for i in range(4):
            ans+=min(num1[i],num2[i],num3[i])
        return int(ans)



