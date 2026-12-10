class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        hash_set: Set[str] = set(["b", "a", "l", "o", "n"])
        hash_map: Dict[str, int] = {char: 0 for char in hash_set}

        for char in text: 
            if char in hash_set:
                hash_map[char] = hash_map.get(char, 0) + 1

        curr_min: int = 10001

        for char, occurrences in hash_map.items(): 
            if char == "l" or char == "o": 
                curr_min = min(curr_min, occurrences // 2)
            else: 
                curr_min = min(curr_min, occurrences)

        return curr_min if curr_min != 10001 else 0

        