class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        n = len(seq)
        ans = [0] * n

        st = []
        for i, x in enumerate(seq):
            if x == '(':
                if not st or st[-1] == 1:
                    st.append(0)
                    ans[i] = 0
                else:
                    st.append(1)
                    ans[i] = 1
            else:
                ans[i] = st.pop()

        return ans


class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans = []
        d = 0
        for c in seq:
            if c == '(':
                d += 1
                ans.append(d % 2)
            if c == ')':
                ans.append(d % 2)
                d -= 1
        return ans



        