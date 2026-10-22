from typing import Optional
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# class Solution:
#       #计算链表长度
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
#         node,size = head,1

#         while node.next != None:
#             node = node.next
#             size += 1

#         #删除头节点情况
#         if size == n :
#             if size == 1:
#                 return None
#             else:
#                 return head.next


#         #删除非头节点情况
#         node = head
#         for _ in range(size-n-1):
#             node = node.next
#         node.next = node.next.next
#         return head

# class Solution:
#       #计算链表长度
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
#         #设置哨兵点位,合并两种情况
#         #所谓“哨兵”就是用一个特殊值来作为数组的边界，
#         #使用“哨兵”可以少用一条判断语句，所以可以提高程序的效率
#         node,size = head,1

#         while node.next != None:
#             node = node.next
#             size += 1


#         dummy = ListNode(None,head) #哨兵点
#         node = dummy
#         for _ in range(size-n):
#             node = node.next
#         node.next = node.next.next
#         return dummy.next

# class Solution:
#     #栈实现 消耗内存
#     def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
#         dummy = ListNode(0, head) #哨兵
#         stack = list()
#         cur = dummy
#         while cur:
#             stack.append(cur)
#             cur = cur.next
        
#         for _ in range(n):
#             stack.pop()

#         prev = stack[-1]
#         prev.next = prev.next.next
#         return dummy.next

class Solution:
    #双指针
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head) #哨兵

        i,j= dummy,head     #i在j前面
        for _ in range(n):  #i与j相隔n
            j = j.next

        while j:            #i和j一起走
            i = i.next
            j = j.next
        
        i.next = i.next.next #此时i为待删除节点的前序节点
        
        return dummy.next


