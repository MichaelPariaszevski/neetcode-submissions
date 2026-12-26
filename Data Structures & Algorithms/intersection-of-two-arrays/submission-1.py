class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hash_set: Set[int] = set()

        for num in nums1: 
            hash_set.add(num)

        result_set: Set[int] = set()

        for num in nums2: 
            if num in hash_set: 
                result_set.add(num)

        return list(result_set)