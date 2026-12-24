class Solution:
    def longestPalindrome(self, s: str) -> int:
        hash_map: Dict[str, int] = {}

        for char in s: 
            hash_map[char] = hash_map.get(char, 0) + 1

        has_odd: bool = False

        total_count: int = 0

        for _, count in hash_map.items(): 
            if count % 2 == 0: 
                total_count += count
            else: 
                total_count += count - 1
                has_odd = True

        return total_count + 1 if has_odd else total_count
        