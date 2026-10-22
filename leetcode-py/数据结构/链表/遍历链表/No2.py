# Definition for singly-linked list.

from typing import Optional
# Optional 是 typing 模块的一部分，所以首先你需要导入它才能使用
# 使用 Optional 的一个常见场景是描述一个函数，
# 该函数在某些条件下可能返回一个值，而在其他条件下可能返回 None

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self,l1:Optional[ListNode],
                    l2:Optional[ListNode],temp = 0)-> Optional[ListNode]:
    #递归

        if l1 is None and l2 is None:
            if temp == 1:
                return ListNode(val=temp)
            else:
                return None
        if l1 is None:
            l1,l2 = l2,l1 #妙笔
        if l2 is None:
            l2.val = 0 ###这里与条件自相矛盾
        
        l1.val = (temp + l1.val + l2.val)%10
        temp = (temp + l1.val + l2.val)//10

        l1.next = self.addTwoNumbers(l1=l1.next,l2=l2.next,temp=temp)
        ###这里的l2可能不存在,发生报错
        return l1

class Solution2:
    def addTwoNumbers(self,l1:Optional[ListNode],
                    l2:Optional[ListNode],temp = 0)-> Optional[ListNode]:
    #递归

        if l1 is None and l2 is None:
            if temp == 1:
                return ListNode(val=temp)
            else:
                return None
        if l1 is None:
            l1,l2 = l2,l1 #妙笔
            
        if l2 is not None:
            l1.val = (temp + l1.val + l2.val)%10
            l1.next = self.addTwoNumbers(l1=l1.next,l2=l2.next,temp = (temp + l1.val + l2.val)//10)
            return l1
        else:
            l1.val = (temp + l1.val)%10
            l1.next = self.addTwoNumbers(l1=l1.next,l2=l2,temp = (temp + l1.val)//10)
            return l1
        ###结果出错

class Solution3:
    """
    时间复杂度:O(n)
    空间复杂度:O(n)
    """
    def addTwoNumbers(self,l1:Optional[ListNode],
                    l2:Optional[ListNode],temp = 0)-> Optional[ListNode]:
    #递归

        if l1 is None and l2 is None:
            if temp == 1:
                return ListNode(val=temp)
            else:
                return None
        if l1 is None:
            l1,l2 = l2,l1 #妙笔
            
        if l2 is not None:
            sum = temp + l1.val + l2.val
            l1.val = sum%10
            l1.next = self.addTwoNumbers(l1=l1.next,l2=l2.next,temp = sum//10)
            return l1
        else:
            sum = temp + l1.val
            l1.val = sum%10
            l1.next = self.addTwoNumbers(l1=l1.next,l2=l2,temp = sum//10)
            return l1
