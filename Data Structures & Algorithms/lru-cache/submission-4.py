class LRUCache:

    def __init__(self, capacity: int):
        self.vals = {}
        self.nodes = {}
        self.head = None
        self.tail = None
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.vals: return -1
        self.update_order(key)
        return self.vals[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.vals:
            self.vals[key] = value
            self.update_order(key)
        else:
            if len(self.vals) == self.capacity: self.delete()
            node = Node(key, next=self.head)
            self.nodes[key] = node
            self.vals[key] = value
            if self.head: self.head.prev = node
            self.head = node
            if not self.tail: self.tail = self.head
    
    def update_order(self, key):
        node = self.nodes[key]
        if node is self.head: return

        node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev
        else: self.tail = node.prev

        node.prev = None
        node.next = self.head
        self.head.prev = node
        self.head = node
        
    
    def delete(self):
        key = self.tail.val
        if self.head is self.tail: self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            if self.tail: self.tail.next = None
        del self.vals[key]
        del self.nodes[key]


class Node:
    def __init__(self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev
