from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# class Solution:
#     #回溯递归
#     def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         # dummy = ListNode(next=head)     #哨兵

#         if not head:
#             return None
#         temp = head.next
#         if not temp:
#             return head
#         head.next = self.swapPairs(temp.next)
#         temp.next = head

#         return temp

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        node0,node1 =dummy,head
        while node1 and node1.next:
            node2 = node1.next
            node3 = node2.next

            node0.next = node2
            node2.next = node1
            node1.next = node3

            node0 = node1
            node1 = node3
        return dummy.next

        

