class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        hash_set: Set[int] = set()

        for num in nums: 
            if num not in hash_set: 
                hash_set.add(num)

        result_arr: List[int] = []

        for num in range(1, len(nums) + 1):
            if num not in hash_set: 
                result_arr.append(num)

        return result_arr 

        