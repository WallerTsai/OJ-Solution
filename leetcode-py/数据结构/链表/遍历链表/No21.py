from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# class Solution:
#     #标记法:标记需要添加的节点
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         if list1 is None:
#             return list2
#         if list2 is None:
#             return list1
        
#         if list1.val > list2.val: #保证list1第一个节点值最小,便于操作
#             list1,list2 = list2,list1

#         dummy = ListNode(0, list1) #哨兵


#         changing_node = list2      #标记节点
#         while list1.next and changing_node:
#             if list1.next.val >= changing_node.val: #连接节点和改变标记节点
#                 temp_node = list1.next
#                 list1.next = changing_node
#                 changing_node = temp_node
#             list1 = list1.next
#         if changing_node:
#             list1.next = changing_node
#         return dummy.next        

# class Solution:
#     # 第三方 法：
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         current_node = ListNode()   #建立第三方节点
#         dummy = current_node        #哨兵
#         while list1 and list2:      #小的节点添加到第三方节点
#             if list1.val < list2.val:
#                 current_node.next = list1
#                 list1 = list1.next
#             else:
#                 current_node.next = list2
#                 list2 = list2.next
#             current_node = current_node.next
#         #处理剩余值
#         current_node.next = list1 if list1 else list2
#         return dummy.next

class Solution:
    #递归
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        if list1.val < list2.val:
            list1.next = self.mergeTwoLists(list1.next,list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1,list2.next)
            return list2

