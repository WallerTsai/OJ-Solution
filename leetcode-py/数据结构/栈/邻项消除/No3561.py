class Solution:
    def resultingString(self, s: str) -> str:
        st = []

        def is_near(a: str, b: str) -> bool:
            d = abs(ord(a) - ord(b))
            return d == 1 or d == 25
        
        for ch in s:
            if st and is_near(st[-1], ch):
                st.pop()
            else:
                st.append(ch)

        return ''.join(st)