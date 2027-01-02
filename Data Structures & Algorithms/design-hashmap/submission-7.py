# Using buckets of ListNodes instead of a single, giant linked list

class ListNode: 
    def __init__(self, key: int = -1, value: int = -1, next: ListNode | None = None): 
        self.key = key
        self.value = value
        self.next = next

class MyHashMap:
    def __init__(self):
        self.buckets: List[ListNode] = [ListNode() for _ in range(1000)]

    def put(self, key: int, value: int) -> None:
        hash_value = key % len(self.buckets)

        prev = self.buckets[hash_value]
        curr = prev.next

        while curr is not None: 
            if curr.key == key: 
                curr.value = value
                return None
            prev = prev.next
            curr = curr.next

        prev.next = ListNode(key, value, None)
        return None

    def get(self, key: int) -> int:
        hash_value: int = key % len(self.buckets)

        curr = self.buckets[hash_value]

        while curr is not None: 
            if curr.key == key: 
                return curr.value
            curr = curr.next

        return -1
        

    def remove(self, key: int) -> None:
        hash_value: int = key % len(self.buckets)

        curr = self.buckets[hash_value]

        while curr is not None: 
            if curr.key == key: 
                curr.value = -1
            curr = curr.next

        return None
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)