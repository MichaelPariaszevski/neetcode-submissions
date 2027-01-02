class Solution:
    def findLucky(self, arr: List[int]) -> int:
        hash_map: Dict[int, int] = {}

        for num in arr: 
            hash_map[num] = hash_map.get(num, 0) + 1

        largest_val: int = -1

        for key, value in hash_map.items(): 
            if key == value: 
                largest_val = max(largest_val, key)

        return largest_val if largest_val != -1 else -1

        
        