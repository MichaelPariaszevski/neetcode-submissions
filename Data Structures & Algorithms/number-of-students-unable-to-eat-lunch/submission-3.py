class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        one_count: int  = 0
        zero_count: int = 0

        for i in range(len(students)): 
            if students[i] == 1: 
                one_count += 1
            else: 
                zero_count += 1

        for j in range(len(sandwiches)): 
            if sandwiches[j] == 1: 
                if one_count <= 0: 
                    return len(sandwiches) - j
                else: 
                    one_count -= 1
            else: 
                if zero_count <= 0: 
                    return len(sandwiches) - j
                else: 
                    zero_count -= 1

        return 0


        