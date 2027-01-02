# Quest Cache System Design Q1, doubly linked list, O(N) space, O(1) time

class ListNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.head = ListNode(-1, -1)
        self.tail = ListNode(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.capacity = capacity
        self.size = 0

        self.keyToNode = dict()

    def get(self, key: int) -> int:
        if key in self.keyToNode:
            node = self.keyToNode[key]
            # remove the node from LL
            node.prev.next = node.next
            node.next.prev = node.prev
            # link node to LL head
            node.prev = self.head
            node.next = self.head.next
            # link LL head to node
            self.head.next.prev = node
            self.head.next = node
            return node.value
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.keyToNode:
            self.get(key)
            self.keyToNode[key].value = value
        else:
            node = ListNode(key, value)
            self.keyToNode[key] = node
            node.prev = self.head
            node.next = self.head.next
            self.head.next.prev = node
            self.head.next = node
            self.size += 1
            if self.size > self.capacity:
                evictNode = self.tail.prev
                evictKey = evictNode.key
                del self.keyToNode[evictKey]
                evictNode.prev.next = self.tail
                self.tail.prev = evictNode.prev
                self.size -= 1



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
