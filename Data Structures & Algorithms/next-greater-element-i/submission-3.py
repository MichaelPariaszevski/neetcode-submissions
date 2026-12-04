# Approach using monotonic stack to track next larger element in array

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        index_hash_map: Dict[int, int] = {}

        next_larger_arr = [-1] * len(nums2)

        stack: List[int] = []

        for index, value in enumerate(nums2): 
            while stack and value > nums2[stack[-1]]: 
                top_stack_index = stack.pop(-1)
                next_larger_arr[top_stack_index] = value

            stack.append(index)
            index_hash_map[value] = index

        result: List[int] = []

        for num in nums1: 
            result.append(next_larger_arr[index_hash_map[num]])

        return result

        

        

        