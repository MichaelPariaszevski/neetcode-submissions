class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        arr: List[Tuple(str, int)] = []

        for i in range(len(names)): 
            arr.append((names[i], heights[i]))

        sorted_arr = sorted(arr, key = lambda x: x[1], reverse = True)

        return [name for name, val in sorted_arr]
        