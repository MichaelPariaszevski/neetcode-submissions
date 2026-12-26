class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hash_map_1: Dict[int, int] = {}

        for num in nums1: 
            hash_map_1[num] = hash_map_1.get(num, 0) + 1

        hash_map_2: Dict[int, int] = {}

        for num in nums2: 
            if num in hash_map_1: 
                hash_map_2[num] = hash_map_2.get(num, 0) + 1

        result: List[int] = []

        for key in hash_map_2.keys(): 
            result.append(key)

        return result

        