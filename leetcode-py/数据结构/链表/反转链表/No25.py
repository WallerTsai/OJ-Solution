from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# class Solution:
#     def reverse_Linked_List(self,head: Optional[ListNode],res_dummy:ListNode)-> Optional[ListNode]:
#         """
#         @func_name: reverse_Linked_List
        
#         @description: 反转链表,返回尾部节点,第二个参数为反转后的哨兵节点
        
#         @param:
#         head (Optional[ListNode]): 头节点
#         res_dummy (ListNode): 反转后的哨兵节点
        
#         @return:
#         Optional[ListNode]; 尾部节点
#         """
#         next_node = head.next
#         if  not next_node:
#             res_dummy.next = head
#             return head
#         self.reverse_Linked_List(head.next,res_dummy).next = head
#         return head
    
#     def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
#         res_dummy = moving_node = ListNode(next=head)
#         i = 0

#         while i<k: #找到一组的尾部节点
#             moving_node = moving_node.next
#             if not moving_node:
#                 break
#             i += 1

#         if i == k:  # 成组
#             # 注意两个递归函数的顺序
#             mid_node = self.reverseKGroup(moving_node.next,k)

#             moving_node.next = None
#             tail = self.reverse_Linked_List(head,res_dummy)
            
#             tail.next = mid_node
#             return res_dummy.next
#         else:       # 不成组，直接返回头节点
#             return head

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        length = 0
        cur_node = head
        while cur_node:
            length += 1
            cur_node = cur_node.next

        p = dummy = ListNode(next=head)
        
        while length >=k:
            length -= k
            # 开始反转
            cur_node = p.next
            pre_node = None
            for _ in range(k):
                next_node = cur_node.next
                cur_node.next = pre_node
                pre_node = cur_node
                cur_node = next_node

            # 处理后续
            temp = p.next
            p.next.next = cur_node
            p.next = pre_node
            p = temp

        return dummy.next

if __name__ == "__main__":
    fun = Solution()
    e = ListNode(val=5)
    d = ListNode(val=4,next=e)
    c = ListNode(val=3,next=d)
    b = ListNode(val=2,next=c)
    a = ListNode(val=1,next=b)

    # dummy = ListNode()
    # head = fun.reverse_Linked_List(a,dummy)

    res = fun.reverseKGroup(a,3)
    print(res.val)
