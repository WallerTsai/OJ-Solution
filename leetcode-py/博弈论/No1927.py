class Solution:
    def sumGame(self, num: str) -> bool:
        n = len(num)
        n1 = n2 = q1 = q2 = 0
        for x in num[:n // 2]:
            if x == '?':
                q1 += 1
            else:
                n1 += int(x)

        for x in num[n // 2:]:
            if x == '?':
                q2 += 1
            else:
                n2 += int(x)

        print(n1, n2, q1, q2)
        if (q1 + q2) % 2 == 1:
            print(1)
            return True
        elif q1 == q2 == 0:
            return n1 != n2
        else:
            return n1 - n2 != (q2 - q1) * 9 // 2