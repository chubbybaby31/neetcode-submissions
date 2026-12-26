# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        count = 0

        while curr:
            count += 1
            curr = curr.next
        
        target = count - n

        curr = head
        p = None
        count = 0

        while count < target:
            p = curr
            curr = curr.next
            count += 1
        if p: p.next = curr.next
        else: head = curr.next
        curr = None

        return head