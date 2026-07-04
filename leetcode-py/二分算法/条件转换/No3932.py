class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        print(pow(r, 1/k))
        a = int(pow(r, 1/k))
        if pow(a + 1, k) <= r:
            a += 1
        print(a)

        print(pow(l, 1/k))
        b = int(pow(l, 1/k))
        if l == 0:
            b = -1
        elif pow(b, k) >= l:
            b -= 1
        print(b)
            
        return a - b
    


class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:

        def calc(x: int):
            left, right = 0, x + 1
            while left < right:
                mid = (left + right) // 2
                if pow(mid, k) <= x:
                    left = mid + 1
                else:
                    right = mid
                
            return left - 1

        return calc(r) - calc(l - 1) 
