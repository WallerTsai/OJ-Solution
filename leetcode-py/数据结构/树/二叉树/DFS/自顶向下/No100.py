from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def check(root1:TreeNode,root2:TreeNode):
            if root1.val == root2.val:
                return True
            else:
                return False


        if p is None and q is None:
            return True
        if p is None:
            return False
        if q is None:
            return False
        
        flat = check(p,q)
        if flat is True:
            left_flat = self.isSameTree(p.left,q.left)
            right_falt = self.isSameTree(p.right,q.right)
            if left_flat is True and right_falt is True:
                return True
        
        return False