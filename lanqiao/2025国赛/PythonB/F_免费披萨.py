import sys
import math
from itertools import permutations

input = sys.stdin.read
out = sys.stdout.write

def solve():
    line = input().strip()
    if not line:
        return
    n = int(line)
    
    maxx = 0
    ans = float('inf')
    
    for p_tuple in permutations(range(1, 9)):

        base_str = "".join(map(str, p_tuple))
        
        for i in range(9):
            for j in range(1, 9):

                o_str = base_str[:i] + str(j) + base_str[i:]
                o = int(o_str)
                

                cg = math.gcd(o, n)
                
                if cg > maxx:
                    maxx = cg
                    ans = o
                elif cg == maxx and o < ans:
                    ans = o
                    
    out(str(ans) + "\n")

if __name__ == '__main__':
    main_count = 1
    solve()