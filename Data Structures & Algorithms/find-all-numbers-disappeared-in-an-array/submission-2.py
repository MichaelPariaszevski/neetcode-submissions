class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        hash_set: Set[int] = set([num for num in range(1, len(nums) + 1)])
        
        for num in nums: 
            if num in hash_set: 
                hash_set.remove(num)

        return list(hash_set)
        