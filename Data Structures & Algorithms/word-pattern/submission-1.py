class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        word_arr: List[int] = s.split(" ")

        if len(pattern) != len(word_arr): 
            return False

        hash_map_char_word: Dict[str, str] = {}
        hash_map_word_char: Dict[str, str] = {}

        for i in range(len(pattern)): 
            if (pattern[i] in hash_map_char_word and hash_map_char_word[pattern[i]] != word_arr[i]) or (word_arr[i] in hash_map_word_char and hash_map_word_char[word_arr[i]] != pattern[i]): 
                return False

            hash_map_char_word[pattern[i]] = word_arr[i]
            hash_map_word_char[word_arr[i]] = pattern[i]

        return True 
            

        