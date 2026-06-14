from typing import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 递归实现:非常巧妙,值得学习
        # 时间复杂度：O(n)
        # 空间复杂度：O(n)
        def reverse_list(head):
            # 基本情况：如果链表为空或只有一个节点
            if not head or not head.next:
                return head
            
            # 递归反转剩余链表
            new_head = reverse_list(head.next)
            
            # 反转当前节点
            head.next.next = head
            head.next = None
            
            return new_head
        
class Solution:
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
