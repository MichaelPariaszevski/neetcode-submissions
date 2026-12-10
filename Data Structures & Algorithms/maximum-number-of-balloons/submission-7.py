class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        hash_map: Dict[str, int] = {}
        hash_set: Set[str] = set(["b", "a", "l", "o", "n"])

        for char in text: 
            if char in hash_set:
                hash_map[char] = hash_map.get(char, 0) + 1

        if len(hash_map) < 5: 
            return 0

        curr_min: int = 10001

        for char, occurrences in hash_map.items(): 
            if char == "l" or char == "o": 
                curr_min = min(curr_min, occurrences // 2)
            else: 
                curr_min = min(curr_min, occurrences)

        return curr_min