# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        
        count //= k

        if count == 0: return head

        curr = head
        pp = p = None
        end_points = []
        while count > 0:
            for i in range(k):
                if i == 0: end = curr
                if i == k - 1:
                    end_points.append(curr)
                    end_points.append(end)
                pp = p
                p = curr
                curr = curr.next
                p.next = pp
            count -= 1
        if curr: end_points.append(curr)
        else: end_points.append(None)

        head = end_points[0]
        for i in range(1, len(end_points), 2):
            end_points[i].next = end_points[i + 1]

        return head
