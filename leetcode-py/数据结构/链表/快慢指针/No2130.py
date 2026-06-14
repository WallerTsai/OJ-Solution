from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    # No 876
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        p1 = p2 = head
        while p2 and p2.next:
            p1 = p1.next
            p2 = p2.next.next
        return p1
    # No 206
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 指针法
        # 时间复杂度：O(n)
        # 空间复杂度：O(1)
        pre_node = None
        cur_node = head
        while cur_node:
            next_node = cur_node.next
            cur_node.next = pre_node
            pre_node = cur_node
            cur_node = next_node
        return pre_node
        
    def pairSum(self, head: Optional[ListNode]) -> int:
        mid = self.middleNode(head)

        head2 = self.reverseList(mid)

        ans = -1
        while head and head2:
            ans = max(ans, head.val + head2.val)
            head = head.next
            head2 = head2.next

        return ans 



class Solution:
    # 灵神
    def pairSum(self, head: Optional[ListNode]) -> int:
        ans = 0
        left = head

        def dfs(right: Optional[ListNode]) -> None:
            # 「递」，先把 right 移到链表末尾
            if right.next:
                dfs(right.next)
            # 「归」的过程就是在从右到左遍历链表
            nonlocal ans, left
            ans = max(ans, left.val + right.val)
            left = left.next  # left 往右走
            # 归，right 会往左走

        dfs(head)
        return ans