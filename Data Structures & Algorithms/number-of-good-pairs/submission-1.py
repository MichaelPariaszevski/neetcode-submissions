class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        hash_map: Dict[int, List[int]] = {}

        result: int = 0

        for i in range(len(nums)): 
            if nums[i] in hash_map: 
                result += len(hash_map[nums[i]])
                hash_map[nums[i]] = hash_map[nums[i]] + [i]
            else: 
                hash_map[nums[i]] = [i]

        return result
        