from typing import Optional, Any


class _Node:
    __slots__ = ("key", "prev", "next")

    def __init__(self, key):
        self.key = key
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head: Optional[_Node] = None
        self.tail: Optional[_Node] = None

    def push_front(self, node: _Node):
        node.prev = None
        node.next = self.head
        if self.head:
            self.head.prev = node
        self.head = node
        if self.tail is None:
            self.tail = node

    def push_back(self, node: _Node):
        node.next = None
        node.prev = self.tail
        if self.tail:
            self.tail.next = node
        self.tail = node
        if self.head is None:
            self.head = node

    def remove(self, node: _Node):
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None

    def move_to_front(self, node: _Node):
        if node is self.head:
            return
        self.remove(node)
        self.push_front(node)

    def pop_back(self) -> Optional[_Node]:
        if not self.tail:
            return None
        node = self.tail
        self.remove(node)
        return node

    def pop_front(self) -> Optional[_Node]:
        if not self.head:
            return None
        node = self.head
        self.remove(node)
        return node


# Eviction Policy Interface
class EvictionPolicy:
    def insert(self, key): raise NotImplementedError
    def touch(self, key): raise NotImplementedError
    def remove(self, key): raise NotImplementedError
    def evict(self): raise NotImplementedError


# LRU Policy
class LRUEvictionPolicy(EvictionPolicy):
    def __init__(self):
        self.list = DoublyLinkedList()
        self.nodes = {}

    def insert(self, key):
        if key in self.nodes:
            self.touch(key)
            return
        node = _Node(key)
        self.nodes[key] = node
        self.list.push_front(node)

    def touch(self, key):
        node = self.nodes.get(key)
        if node:
            self.list.move_to_front(node)

    def remove(self, key):
        node = self.nodes.pop(key, None)
        if node:
            self.list.remove(node)

    def evict(self):
        node = self.list.pop_back()
        if not node:
            return None
        self.nodes.pop(node.key, None)
        return node.key


# FIFO Policy
class FIFOEvictionPolicy(EvictionPolicy):
    def __init__(self):
        self.list = DoublyLinkedList()
        self.nodes = {}

    def insert(self, key):
        if key in self.nodes:
            return
        node = _Node(key)
        self.nodes[key] = node
        self.list.push_back(node)

    def touch(self, key):
        pass  

    def remove(self, key):
        node = self.nodes.pop(key, None)
        if node:
            self.list.remove(node)

    def evict(self):
        node = self.list.pop_front()
        if not node:
            return None
        self.nodes.pop(node.key, None)
        return node.key


class Cache:
    """Main cache class with O(1) get/put and pluggable eviction policy."""
    def __init__(self, capacity: int, policy: EvictionPolicy):
        if capacity <= 0:
            raise ValueError("Capacity must be > 0")
        self.capacity = capacity
        self.policy = policy
        self.store = {}

    def get(self, key):
        if key not in self.store:
            return None
        self.policy.touch(key)
        return self.store[key]

    def put(self, key, value):
        if key in self.store:
            self.store[key] = value
            self.policy.touch(key)
            return

        if len(self.store) >= self.capacity:
            evicted = self.policy.evict()
            if evicted is not None:
                self.store.pop(evicted, None)

        self.store[key] = value
        self.policy.insert(key)

    def delete(self, key):
        if key in self.store:
            self.store.pop(key)
            self.policy.remove(key)


# Simple demo
if __name__ == "__main__":
    print("LRU Example:")
    c = Cache(3, LRUEvictionPolicy())
    c.put("A", 1)
    c.put("B", 2)
    c.put("C", 3)
    c.get("A")
    c.put("D", 4)  # Should evict B
    print(c.store)

    print("FIFO Example:")
    c2 = Cache(3, FIFOEvictionPolicy())
    c2.put("A", 1)
    c2.put("B", 2)
    c2.put("C", 3)
    c2.put("D", 4)  # Should evict A
    print(c2.store)
