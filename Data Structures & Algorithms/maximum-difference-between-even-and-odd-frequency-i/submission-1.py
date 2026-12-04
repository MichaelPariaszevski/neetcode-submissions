class Solution:
    def maxDifference(self, s: str) -> int:
        hash_map: Dict[str, int] = {}

        for char in s: 
            hash_map[char] = hash_map.get(char, 0) + 1

        max_odd = 0
        min_even = 101

        for value in hash_map.values(): 
            if value % 2 == 0 and value < min_even: 
                min_even = value
            elif value % 2 == 1 and value > max_odd: 
                max_odd = value

        return max_odd - min_even