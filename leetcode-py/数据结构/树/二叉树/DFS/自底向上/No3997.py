class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def countDominantNodes(self, root: TreeNode | None) -> int:
        ans = 0

        def dfs(node: TreeNode):
            if node is None:
                return -1
            
            x = node.val
            mx = max(x, dfs(node.left), dfs(node.right))

            nonlocal ans
            if mx == x:
                ans += 1

            return mx
        
        dfs(root)

        return ans