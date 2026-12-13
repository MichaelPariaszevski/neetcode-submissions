class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        counter: int = 0

        hash_map: Dict[str, int] = {}

        for char in chars: 
            hash_map[char] = hash_map.get(char, 0) + 1

        for word in words: 
            curr_hash_map = hash_map.copy()
            can_add: bool = True
            for char in word: 
                if char in curr_hash_map and curr_hash_map[char] > 0: 
                    curr_hash_map[char] -= 1
                else: 
                    can_add = False
                    break

            if can_add: 
                counter += len(word)

        return counter

        