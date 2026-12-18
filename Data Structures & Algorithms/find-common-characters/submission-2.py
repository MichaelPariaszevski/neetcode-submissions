class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        hash_map: Dict[str, int] = {}

        for i in range(len(words)): 
            curr_hash_map: Dict[str, int] = {}
            for char in words[i]: 
                curr_hash_map[char] = curr_hash_map.get(char, 0) + 1
            for char in hash_map: 
                if char not in curr_hash_map: 
                    curr_hash_map[char] = 0

            if i == 0: 
                hash_map = curr_hash_map
            else: 
                for char, count in curr_hash_map.items(): 
                    if char not in hash_map: 
                        continue
                    else: 
                        hash_map[char] = min(hash_map[char], count)


        result_arr: List[int] = []

        for char, count in hash_map.items(): 
            for i in range(count): 
                result_arr.append(char)

        return result_arr
        