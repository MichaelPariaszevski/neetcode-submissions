class Solution:
    def isPathCrossing(self, path: str) -> bool:
        current_location: Tuple[int, int] = (0, 0)
        hash_set: Set[Tuple[int, int]] = set()
        hash_set.add(current_location)

        for char in path: 
            if char == "N": 
                new_location = (current_location[0], current_location[1] + 1)
                if new_location in hash_set: 
                    return True
                hash_set.add(new_location)
                current_location = new_location
            elif char == "S": 
                new_location = (current_location[0], current_location[1] - 1)
                if new_location in hash_set: 
                    return True
                hash_set.add(new_location)
                current_location = new_location
            elif char == "E": 
                new_location = (current_location[0] + 1, current_location[1])
                if new_location in hash_set: 
                    return True
                hash_set.add(new_location)
                current_location = new_location
            elif char == "W": 
                new_location = (current_location[0] - 1, current_location[1])
                if new_location in hash_set: 
                    return True
                hash_set.add(new_location)
                current_location = new_location

        return False