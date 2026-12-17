class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        arr: List[int] = [0] * len(nums)
        result_arr: List[int] = []

        for i in range(len(nums)): 
            if arr[nums[i] - 1] == 1: 
                result_arr.append(nums[i])
            arr[nums[i] - 1] = 1

        for i in range(len(arr)): 
            if arr[i] == 0: 
                result_arr.append(i + 1)

        return result_arr

        