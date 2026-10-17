from functools import cache
from typing import List,Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    # 不会写，看别人思路的
    # cache是自己想的
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:

        cache = [[-1 for _ in range(n)] for _ in range(n)]
        def trackback(start:int,n:int) -> List[Optional[TreeNode]]:
            if start>n:
                return[None]
            
            if cache[start-1][n-1] != -1:
                return cache[start-1][n-1]

            res = []

            for i in range(start,n+1):
                for left_node in trackback(start,i-1):
                    for right_node in trackback(i+1,n):
                        root = TreeNode(i)
                        root.left = left_node
                        root.right = right_node
                        res.append(root)
            
            cache[start-1][n-1] = res
            return res
        
        return trackback(1,n)



# 2026年10月16日

class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:

        def dfs(left, right):
            if left >= right:
                return [None]

            res = []

            for i in range(left, right):
                left_li = dfs(left, i)
                right_li = dfs(i + 1, right)

                for l in left_li:
                    for r in right_li:
                        node = TreeNode(
                            val=i,
                            left=l,
                            right=r
                        )
                        res.append(node)

            return res

        return dfs(1, n + 1)


class Solution:
    def generateTrees(self, n: int) -> list[TreeNode | None]:

        @cache
        def dfs(left, right):
            if left >= right:
                return [None]

            res = []

            for i in range(left, right):
                left_li = dfs(left, i)
                right_li = dfs(i + 1, right)

                for l in left_li:
                    for r in right_li:
                        node = TreeNode(
                            val=i,
                            left=l,
                            right=r
                        )
                        res.append(node)

            return res

        ans = dfs(1, n + 1)
        dfs.cache_clear()
        return ans