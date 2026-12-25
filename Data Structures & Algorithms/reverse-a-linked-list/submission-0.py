# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None
        pprev = None

        while current != None:
            pprev = prev
            prev = current
            current = current.next
            prev.next = pprev

        return prev