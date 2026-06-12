from typing import List


class TreeAncestor:
    # 灵神 LCA模板
    def __init__(self, n: int, parent: List[int]):
        m = n.bit_length() - 1
        pa = [[p] + [-1] * m for p in parent]
        for i in range(m):
            for j in range(n):
                p = pa[j][i]
                if p != -1:
                    pa[j][i + 1] = pa[p][i]

        self.pa = pa


    def getKthAncestor(self, node: int, k: int) -> int:
        for i in range(k.bit_length()):
            if k >> i & 1:
                node = self.pa[node][i]
                if node < 0:
                    break
        return node


    def getKthAncestor2(self, node: int, k: int) -> int:
        # 另一种写法，不断去掉 k 的最低位的 1
        while k and node != -1:
            low_bit = k & -k
            node = self.pa[node][low_bit.bit_length() - 1]
            k ^= low_bit
        return node


