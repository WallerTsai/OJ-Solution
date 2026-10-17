from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    # No 2471 改
    def minSwaps(self, nums: list[int]) -> int:
        n = len(nums)

        order = sorted(
            range(n),
            key=lambda i:  nums[i]
        )

        ans = 0
        for i in range(n):
            while order[i] != i:
                j = order[i]
                order[i], order[j] = order[j], order[i]
                ans += 1

        return ans
    
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        ans = 0
        q = [root]
        while q:
            nums = []
            nx_q = []
            for node in q:
                nums.append(node.val)

                if node.left:
                    nx_q.append(node.left)
                if node.right:
                    nx_q.append(node.right)

            ans += self.minSwaps(nums)

            q = nx_q

        return ans


class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        ans = 0
        q = [root]
        while q:
            nums = []
            nx_q = []
            for node in q:
                nums.append(node.val)

                if node.left:
                    nx_q.append(node.left)
                if node.right:
                    nx_q.append(node.right)

            n = len(nums)
                
            order = sorted(
                range(n),
                key=lambda i:  nums[i]
            )
    
            for i in range(n):
                while order[i] != i:
                    j = order[i]
                    order[i], order[j] = order[j], order[i]
                    ans += 1

            q = nx_q

        return ans
        