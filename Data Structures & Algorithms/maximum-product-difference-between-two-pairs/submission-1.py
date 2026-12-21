class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        sorted_arr: List[int] = sorted(nums)

        return (sorted_arr[-1] * sorted_arr[-2]) - (sorted_arr[0] * sorted_arr[1])
        