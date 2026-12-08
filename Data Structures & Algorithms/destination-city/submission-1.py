class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        hash_map: Dict[str, str] = {}

        path_set: Set[str] = set()

        for start, end in paths: 
            hash_map[start] = end
            path_set.add(start)
            path_set.add(end)

        for dest in path_set: 
            if dest not in hash_map: 
                return dest
