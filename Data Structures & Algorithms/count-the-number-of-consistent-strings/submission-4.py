class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        hash_set: Set[str] = set()

        for char in allowed: 
            hash_set.add(char)

        count: int = 0

        for word in words: 
            add_to_count = True
            for char in word: 
                if char not in hash_set: 
                    add_to_count = False
                    break

            if add_to_count: 
                count += 1

        return count

                    
            