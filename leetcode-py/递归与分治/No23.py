from typing import List,Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        #递归过程中会出现None在lists里
        cleaned_lists = list(filter(lambda x:x is not None,lists))

        length = len(cleaned_lists)

        if length == 0:
            return None
        if length == 1:
            return cleaned_lists[0]
        
        #记录最小节点
        min_index = 0
        temp:ListNode = cleaned_lists[min_index]
        
        #找到最小节点下标
        for i in range(1,length):
            if cleaned_lists[i].val < temp.val :
                min_index = i
                temp = cleaned_lists[min_index]

        cleaned_lists[min_index] = cleaned_lists[min_index].next
        temp.next = self.mergeKLists(cleaned_lists)

        return temp
    #递归超级慢的,浪费空间也大

class Solution:
    #分治+合并两个链表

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

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        length = len(lists)
        if length == 0:     #节点为空
            return None
        if length == 1:
            return lists[0] #直接放回
        left = self.mergeKLists(lists[:length//2])
        right = self.mergeKLists(lists[length//2:])
        return self.mergeTwoLists(left,right)
    
        #浪费空间大

class Solution:
    #分治+合并两个链表

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        current_node = ListNode()   #建立第三方节点
        dummy = current_node        #哨兵
        while list1 and list2:      #小的节点添加到第三方节点
            if list1.val < list2.val:
                current_node.next = list1
                list1 = list1.next
            else:
                current_node.next = list2
                list2 = list2.next
            current_node = current_node.next
        #处理剩余值
        current_node.next = list1 if list1 else list2
        return dummy.next

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        length = len(lists)
        if length == 0:     #节点为空
            return None
        if length == 1:
            return lists[0] #直接放回
        left = self.mergeKLists(lists[:length//2])
        right = self.mergeKLists(lists[length//2:])
        return self.mergeTwoLists(left,right)
