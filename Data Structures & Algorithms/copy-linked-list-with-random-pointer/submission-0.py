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
        copy_to_orig = {}
        orig_to_copy = {}

        curr = head
        new_head = Node(0, None, None)
        curr_nh = new_head

        while curr:
            curr_nh.next = Node(curr.val, None, None)
            curr_nh = curr_nh.next
            copy_to_orig[curr_nh] = curr
            orig_to_copy[curr] = curr_nh
            curr = curr.next
        
        new_head = new_head.next
        curr = new_head

        while curr:
            orig = copy_to_orig[curr]
            curr.random = orig_to_copy[orig.random] if orig.random else None
            curr = curr.next
        
        return new_head