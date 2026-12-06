class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        hash_map: Dict[str, int] = {}

        for char in magazine: 
            hash_map[char] = hash_map.get(char, 0) + 1

        for char in ransomNote: 
            if char not in hash_map or hash_map[char] <= 0:
                return False
            hash_map[char] -= 1

        return True

        