# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0: return
        return self.merge(lists, 0, len(lists) - 1)
    
    def merge(self, lists, start, end):
        if start == end: return lists[start]

        mid = (start + end) // 2

        left = self.merge(lists, start, mid)
        right = self.merge(lists, mid + 1, end)

        head = ListNode()
        curr = head

        while left and right:
            if left.val < right.val: 
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next

            curr = curr.next
        
        while left:
            curr.next = left
            left = left.next
            curr = curr.next
        

        while right:
            curr.next = right
            right = right.next
            curr = curr.next
        
        return head.next
        

            

    
