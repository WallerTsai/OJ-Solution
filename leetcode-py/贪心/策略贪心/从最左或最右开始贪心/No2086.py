class Solution:
    # 好久没注意到：py 的 count() 是不计算重叠匹配
    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in "H" + hamsters + "H":
            return -1
        print(hamsters.count("H.H"))
        return hamsters.count("H") - hamsters.count("H.H")
    