class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        di = {ch: i for i, ch in enumerate(s)}

        st = []
        vis = set()

        for i, ch in enumerate(s):
            if ch in vis:
                continue

            while st and ch < st[-1] and di[st[-1]] > i:
                temp = st.pop()
                vis.discard(temp)

            st.append(ch)
            vis.add(ch)

        return ''.join(st)