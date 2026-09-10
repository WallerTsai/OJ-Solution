from typing import NamedTuple

class NodeBase(NamedTuple):
    total: int
    count: int

    @property
    def mean(self) -> int:
        return self.total // self.count if self.count else 0

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        ans = 0

        def dfs(node: TreeNode | None) -> NodeBase:
            nonlocal ans

            if node is None:
                return NodeBase(0, 0)

            lt, lc = dfs(node.left)    
            rt, rc = dfs(node.right)

            nn = NodeBase(lt + rt + node.val, lc + rc + 1)
            if nn.mean == node.val:
                ans += 1

            return nn                  

        dfs(root)
        return ans  # 我已给工程逼疯