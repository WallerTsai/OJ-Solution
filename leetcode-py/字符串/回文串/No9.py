class Solution_1:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        if len(s) <= 1:
            return True
        if s[::-1] == s :
            return True
        else:
            return False
        
class Solution_2:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        temt,num = x,0
        while temt != 0:
            num = num * 10 +temt % 10
            temt // 10
        return num == x

