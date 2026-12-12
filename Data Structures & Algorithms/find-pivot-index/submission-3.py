class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        curr_right_sum: int = sum(nums)
        curr_left_sum: int = 0

        curr_index: int = 0

        while curr_index < len(nums): 
            curr_right_sum -= nums[curr_index]

            if curr_right_sum == curr_left_sum: 
                return curr_index

            curr_left_sum += nums[curr_index]

            curr_index += 1

        return -1        