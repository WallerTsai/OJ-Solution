class Solution:
    def removeKdigits(self, nums: str, k: int) -> str:
        st = []
        for i, num in enumerate(nums):
            while k and st and st[-1] > num:
                st.pop()
                k -= 1
            st.append(num)

        if k:
            st = st[:-k]

        return ''.join(st).lstrip('0')  or '0'

        