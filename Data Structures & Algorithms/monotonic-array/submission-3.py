class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        increasing: bool = True
        decreasing: bool = True

        for i in range(len(nums) - 1): 
            if increasing and nums[i] > nums[i + 1]: 
                increasing = False
            if decreasing and nums[i] < nums[i + 1]: 
                decreasing = False

        return increasing or decreasing