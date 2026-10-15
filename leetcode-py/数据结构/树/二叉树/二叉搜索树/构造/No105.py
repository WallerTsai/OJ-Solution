from typing import List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pos_map = {value: index for index, value in enumerate(inorder)}
        n = len(preorder)
        cur = 0
        def dfs(left, right):
            nonlocal cur
            if cur >= n:
                return None

            if left > right:
                return None

            x = preorder[cur]
            cur += 1

            node = TreeNode(val=x)
            mid = pos_map[x]

            node.left = dfs(left, mid - 1)
            node.right = dfs(mid + 1, right)

            return node

        return dfs(0, n)
        

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pos_map = {value: index for index, value in enumerate(inorder)}
        n = len(preorder)

        def dfs(i, left, right):

            if left > right:
                return None

            x = preorder[i]

            node = TreeNode(val=x)
            mid = pos_map[x]

            node.left = dfs(i + 1, left, mid - 1)
            node.right = dfs(mid - left + i + 1, mid + 1, right)

            return node

        return dfs(0, 0, n - 1)



class Solution:
    # leetcode 官方 迭代法 非常巧妙
    def buildTree(self, preorder: List[int], inorder: List[int]) -> TreeNode:
        if not preorder:
            return None

        root = TreeNode(preorder[0])
        stack = [root]
        inorderIndex = 0
        for i in range(1, len(preorder)):
            preorderVal = preorder[i]
            node = stack[-1]
            if node.val != inorder[inorderIndex]:
                node.left = TreeNode(preorderVal)
                stack.append(node.left)
            else:
                while stack and stack[-1].val == inorder[inorderIndex]:
                    node = stack.pop()
                    inorderIndex += 1
                node.right = TreeNode(preorderVal)
                stack.append(node.right)

        return root