from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        flat = True
        def dps(root: Optional[TreeNode]):
            nonlocal flat
            if not root:
                left_num = dps(root.left) + 1
                right_num = dps(root.right) + 1
                if abs(left_num-right_num) > 1:
                    flat = False
                return max(left_num,right_num)
            else:
                return 0

        dps(root)
        return flat