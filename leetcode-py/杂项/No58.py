class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        res_list = s.split()
        return len(res_list[-1])