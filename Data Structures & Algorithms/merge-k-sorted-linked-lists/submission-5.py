# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0: return
        
        while len(lists) > 1:
            merged_lists = []

            for i in range(0, len(lists), 2):
                left = lists[i]
                right = lists[i + 1] if i + 1 < len(lists) else None
                merged_lists.append(self.merge(left, right))
            
            lists = merged_lists
        
        return lists[0]
    
    def merge(self, left, right):
        if not right: return left

        curr = head = ListNode()
        while left and right:
            if left.val < right.val:
                curr.next = left
                left = left.next 
            else:
                curr.next = right
                right = right.next
            curr = curr.next
        
        curr.next = left if left else right

        return head.next
            

    
