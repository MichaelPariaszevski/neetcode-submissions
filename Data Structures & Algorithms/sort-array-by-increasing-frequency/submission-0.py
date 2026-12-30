class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        hash_map: Dict[int, int] = {}

        for num in nums: 
            hash_map[num] = hash_map.get(num, 0) + 1

        sorted_list: List[Tuple[int, int]] = sorted(hash_map.items(), key = lambda item: (-item[1], item[0]), reverse = True)

        result: List[int] = []

        for key, value in sorted_list: 
            for i in range(value): 
                result.append(key)

        return result