"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        orig_to_copy = {}

        curr = head
        new_head = Node(0, None, None)
        curr_nh = new_head

        while curr:
            curr_nh.next = Node(curr.val, None, None)
            curr_nh = curr_nh.next
            orig_to_copy[curr] = curr_nh
            curr = curr.next
        
        new_head = new_head.next
        curr = head
        curr_nh = new_head

        while curr:
            curr_nh.random = orig_to_copy[curr.random] if curr.random else None
            curr = curr.next
            curr_nh = curr_nh.next
        
        return new_head