# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s = 0
        head = ListNode(0)
        curr = head
        while l1 and l2:
            s += l1.val + l2.val
            curr.next = ListNode(s % 10)
            curr = curr.next
            l1 = l1.next
            l2 = l2.next
            s //= 10
        
        while l1:
            s += l1.val
            curr.next = ListNode(s % 10)
            curr = curr.next
            l1 = l1.next
            s //= 10
        
        while l2:
            s += l2.val
            curr.next = ListNode(s % 10)
            curr = curr.next
            l2 = l2.next
            s //= 10
        
        if s != 0:
            curr.next = ListNode(s)
        
        return head.next

