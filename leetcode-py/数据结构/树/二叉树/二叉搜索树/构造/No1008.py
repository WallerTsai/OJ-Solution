from math import inf
from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def bstFromPreorder(self, preorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)
        cur = 0

        def dfs(low, hight):
            nonlocal cur
            if cur == n:
                return None

            x = preorder[cur]

            # 不属于这部分了
            if not low < x < hight:
                return None

            cur += 1
            node = TreeNode(val=x)

            node.left = dfs(low, x)
            node.right = dfs(x, hight)

            return node

        return dfs(-inf, inf)


class Solution:
    def bstFromPreorder(self, preorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)

        def dfs(node_list: list[int]):
            if not node_list:
                return None

            x = node_list.pop(0)
            node = TreeNode(val = x)
            left, right = [], []
            for i in node_list:
                if i <= x:
                    left.append(i)
                else:
                    right.append(i)

            node.left = dfs(left)
            node.right = dfs(right)

            return node

        return dfs(preorder)
