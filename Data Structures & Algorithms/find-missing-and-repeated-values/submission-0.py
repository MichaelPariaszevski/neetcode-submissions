class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        hash_map: Dict[int, int] = {number: 0 for number in range(1, (len(grid) ** 2) + 1)}

        for i in range(len(grid)): 
            for j in range(len(grid[0])): 
                hash_map[grid[i][j]] += 1

        result: List[int] = [0] * 2

        for number, iterations in hash_map.items(): 
            if iterations == 0: 
                result[1] = number
            elif iterations == 2: 
                result[0] = number

        return result

        