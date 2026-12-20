class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        sorted_arr: List[int] = sorted(heights)

        counter: int = 0

        for i in range(len(heights)): 
            if heights[i] != sorted_arr[i]: 
                counter += 1

        return counter
        