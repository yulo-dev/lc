class ListNode:
    def __init__(self, key = None, val = None):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.mapping = {}
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def __remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def __add(self, node):
        node.next = self.head.next
        self.head.next.prev = node

        node.prev = self.head
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.mapping:
            return -1

        node = self.mapping[key]
        #remove from the current place
        self.__remove(node)
        #add to the most recently used place 
        self.__add(node)

        return node.val
        
    def put(self, key: int, value: int) -> None:
        if key not in self.mapping:
            new_node = ListNode(key, value)
            #add to the most recently used place 
            self.__add(new_node)
            self.mapping[key] = new_node
        else:
            node = self.mapping[key]
            node.val = value

            #remove from the current place
            self.__remove(node)
            #add to the most recently used place 
            self.__add(node)

        #check capacity
        if len(self.mapping) > self.cap:
            lru = self.tail.prev
            self.__remove(lru)
            lru_key = lru.key
            del self.mapping[lru_key]

            

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)


# input: capacity, key, 
# output: value of the key
# get & put: O(1)

#[V] dictionary: key, Node; Node.key & value
#[V] get in O(1) V: : by using dict
#[V] remove it from the current place & move it to the front in O(1): : by using DLL
#[V] put in O(1): : by using dict