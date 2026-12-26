# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s = 0
        m = 1
        while l1 and l2:
            s += l1.val * m + l2.val * m
            m *= 10
            l1 = l1.next
            l2 = l2.next
        
        while l1:
            s += l1.val * m
            m *= 10
            l1 = l1.next
        
        while l2:
            s += l2.val * m
            m *= 10
            l2 = l2.next
        
        if s == 0: return ListNode(0)

        head = ListNode(0)
        curr = head

        while s > 0:
            val = s % 10
            s //= 10
            curr.next = ListNode(val)
            curr = curr.next
        
        return head.next

