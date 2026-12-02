class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hash_map_s: Dict[str, str] = {}
        hash_map_t: Dict[str, str] = {}

        for i in range(len(s)): 
            if s[i] not in hash_map_s: 
                if t[i] in hash_map_t: 
                    return False
                hash_map_s[s[i]] = t[i]
                hash_map_t[t[i]] = s[i]
            else: 
                if hash_map_s[s[i]] != t[i]: 
                    return False

        return True
        