from typing import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    # 指针法
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:\
        #存在着left == 1 的特殊情况,需要哨兵节点解决问题
        p = dummy = ListNode(next=head)
        
        # 定位 p为反转的前一个节点
        for _ in range(left-1):
            p = p.next

        # 开始反转
        cur_node = p.next
        pre_node = None
        for _ in range(right-left+1):
            next_node = cur_node.next
            cur_node.next = pre_node
            pre_node = cur_node
            cur_node = next_node

        # 处理后续
        p.next.next = cur_node
        p.next = pre_node

        return dummy.next

