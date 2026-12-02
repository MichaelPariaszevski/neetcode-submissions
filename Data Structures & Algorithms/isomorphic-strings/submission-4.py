class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hash_map_s: Dict[str, str] = {}
        t_set: Set[str] = set()

        for i in range(len(s)): 
            if s[i] not in hash_map_s: 
                if t[i] in t_set: 
                    return False
                hash_map_s[s[i]] = t[i]
                t_set.add(t[i])
            else: 
                if hash_map_s[s[i]] != t[i]: 
                    return False

        return True
        