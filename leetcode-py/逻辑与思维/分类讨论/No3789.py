
fmin = lambda x, y : y if x > y else x
fmax = lambda x, y : x if x > y else y
class Solution:
    # 贪心
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:

        if cost1 > cost2:
            cost1, cost2 = cost2, cost1
            need1, need2 = need2, need1

        if costBoth <= cost1 and costBoth <= cost2:
            return costBoth * fmax(need1, need2)
        
        if costBoth >= cost1 and costBoth >= cost2:
            return need1 * cost1 + need2 * cost2
        
        if cost1 <= costBoth <= cost2:
            MIN = fmin(need1, need2)
            return cost1 * fmax(0, need1 - MIN) + costBoth * MIN    # 错误


class Solution:
    # 贪心
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:

        if costBoth <= cost1 and costBoth <= cost2:
            return costBoth * fmax(need1, need2)
        
        if cost1 > cost2:
            cost1, cost2 = cost2, cost1
            need1, need2 = need2, need1
        
        ans = 0
        if need1 > need2:
            ans = cost1 * (need1 - need2) + costBoth * need2
        else:
            ans = cost2 * (need2 - need1) + costBoth * need1

        return min(ans, need1 * cost1 + need2 * cost2)  # 错误
    

class Solution:
    # 贪心
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        
        f1 = need1 * cost1 + need2 * cost2
        MIN = fmin(need1, need2)
        f2 = cost1 * (need1 - MIN) + cost2 * (need2 - MIN) + costBoth * MIN
        f3 = costBoth * fmax(need1, need2)
        return min(f1, f2, f3)



class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        # total = x * cost1 + y * cost2 + z * costBoth 
        # x + z = need1
        # y + z = need2

        # x = need1 - z
        # y = need2 - z

        # total = (need1 - z) * cost1 + (need2 - z) * cost2 + z * costBoth
        #       = (costBoth - cost1 - cost2)z + D 
        #       = kz + D
        # 0 <= z <= min(need1, need2) 

        # if k >= 0: z = 0
        # else z = min(need1, need2)        

        ### 以上建模有问题
        ### ----------------------------------------------------------------------
        ### 正确的
        # x + z >= need1; y + z >= need2; x,y,z >= 0
        # total = x * cost1 + y * cost2 + z * costBoth 

        # x >= max(0, need1 - z); y >= max(0, need2 - z)
        # total = max(0, need1 - z) * cost1 + max(0, need2 - z) * cost2 + z * costBoth

        # 讨论 z :
        # if z >= max(need1, need2): 
        #     total = z * costBoth
        # if 0 <= z < min(need1, need2): 
        #     total = (need1 - z) * cost1 + (need2 - z) * cost2 + z * costBoth
        #           = (costBoth - cost1 - cost2)z  + need1 * cost1 + need2 * cost2
        # if min(need1, need2) <= z < max(need1, need2):
        #     假设 need1 < need2
        #     total = (need2 - z) * cost2 + z * costBoth
        #           = (costBoth - need2)z + need2 * cost2


        a1 = need1 * cost1 + need2 * cost2  # z = 0
        a2 = need1 * costBoth + max(0, need2 - need1) * cost2   # z = need1
        a3 = need2 * costBoth + max(0, need1 - need2) * cost1   # z = need2
        return min(a1, a2, a3)
