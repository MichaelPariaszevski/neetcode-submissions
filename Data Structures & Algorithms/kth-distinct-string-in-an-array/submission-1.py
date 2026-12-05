class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        hash_map: Dict[str, int] = {}

        for char in arr: 
            hash_map[char] = hash_map.get(char, 0) + 1

        result_arr: List[str] = []

        for char in arr: 
            if hash_map[char] == 1: 
                result_arr.append(char)

        return result_arr[k - 1] if k - 1 < len(result_arr) else ""

        