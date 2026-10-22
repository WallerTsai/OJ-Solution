
class Solution:
    def reverse_force(self, x: int) -> int:
        
        if -10 < x < 10:
            return x
        str_x = str(x)
        if str_x[0] != "-":
            str_x = str_x[::-1]
            x = int(str_x)
        else:
            str_x = str_x[:0:-1]
            x = int(str_x)
            x = -x

        if not (- 2**31 <= x <= 2**31 -1):
            return 0
        else:
            return x 

