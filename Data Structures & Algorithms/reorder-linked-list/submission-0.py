class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return

        length = 0
        current = head
        while current:
            length += 1
            current = current.next

        half = (length + 1) // 2
        first_tail = head
        for _ in range(half - 1):
            first_tail = first_tail.next

        current = first_tail.next
        first_tail.next = None

        second = None
        while current:
            next_node = current.next
            current.next = second
            second = current
            current = next_node

        first = head
        while second:
            next_first = first.next
            next_second = second.next

            first.next = second
            second.next = next_first

            first = next_first
            second = next_second

            