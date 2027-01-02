# Linked list approach

class MyHashMap:

    def __init__(self):
        self.hash_arr: List[int] = [-1] * 1_000_001

    def put(self, key: int, value: int) -> None:
        self.hash_arr[key] = value
        return None
        
    def get(self, key: int) -> int:
        return self.hash_arr[key]
        
    def remove(self, key: int) -> None:
        self.hash_arr[key] = -1
        return None
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)