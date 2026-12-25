class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_map: Dict[str, List[int]] = {}

        for index, char in enumerate(s): 
            if char not in hash_map: 
                hash_map[char] = [index]
            else: 
                hash_map[char].append(index)

        lowest_index: int = len(s)

        for char, indexes in hash_map.items(): 
            if len(indexes) == 1 and indexes[0] < lowest_index: 
                lowest_index = indexes[0]

        return lowest_index if lowest_index != len(s) else -1

        