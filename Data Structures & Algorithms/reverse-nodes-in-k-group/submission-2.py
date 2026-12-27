class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        dummy = ListNode(0, head)
        prev_tail = dummy
        curr = head

        for _ in range(length // k):
            group_tail = curr
            prev = None

            for _ in range(k):
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            prev_tail.next = prev
            group_tail.next = curr
            prev_tail = group_tail

        return dummy.next