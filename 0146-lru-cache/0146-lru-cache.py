class ListNode:
    def __init__(self, key = None, val = None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.mapping = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add(self, node):
        node.next = self.head.next
        self.head.next.prev = node

        node.prev = self.head
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.mapping:
            return -1
        
        node = self.mapping[key]

        #remove from current place
        self._remove(node)
        #add to most recent used
        self._add(node)

        return node.val
        
    def put(self, key: int, value: int) -> None:
        if key not in self.mapping:
            node = ListNode(key, value)
            self.mapping[key] = node
            self._add(node)

        else:
            node = self.mapping[key]
            node.val = value
            #remove from current place
            self._remove(node)
            #add to most recent used
            self._add(node)

        if len(self.mapping) > self.cap:
            lru = self.tail.prev
            lru_key = lru.key
            self._remove(lru)
            del self.mapping[lru_key]

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)