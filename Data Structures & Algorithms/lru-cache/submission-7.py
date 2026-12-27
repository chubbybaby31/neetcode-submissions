class LRUCache:

    def __init__(self, capacity: int):
        self.nodes = {}
        self.head = None
        self.tail = None
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.nodes: return -1
        self.update_order(key)
        return self.nodes[key].val
        

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self.nodes[key].val = value
            self.update_order(key)
        else:
            if len(self.nodes) == self.capacity: self.delete()
            node = Node(key, value, next=self.head)
            self.nodes[key] = node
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
        key = self.tail.key
        self.tail = self.tail.prev

        if self.tail: self.tail.next = None
        else: self.head = None

        del self.nodes[key]


class Node:
    def __init__(self, key, val, next=None, prev=None):
        self.val = val
        self.key = key
        self.next = next
        self.prev = prev
