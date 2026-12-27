class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        hash_map: Dict[str, List[int]] = {}

        for i, char in enumerate(s): 
            if char not in hash_map: 
                hash_map[char] = [i]
            else: 
                hash_map[char] = [hash_map[char][0], i]

        result: int = -1

        for char, indexes_list in hash_map.items(): 
            if len(indexes_list) > 1: 
                result = max(result, indexes_list[1] - indexes_list[0] - 1)

        return result

        