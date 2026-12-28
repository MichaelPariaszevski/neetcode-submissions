# Approach, create two lists from s, one starting with the original value for s[0] 
# and the other starting with the opposite value for s[0]. 
# This is since each valid binary alternating string can only start with "0101..." or 
# "1010...". From here, flip bits within each list to find binary alternating string. 

class Solution:
    def minOperations(self, s: str) -> int:
        s_1 = list(s)
        s_2 = list(s)

        s_2[0] = "0" if s_2[0] == "1" else "1"

        result_count_1: int = 0
        result_count_2: int = 1

        for i in range(1, len(s)): 
            if s_1[i] == s_1[i - 1]: 
                if s_1[i] == "0": 
                    s_1[i] = "1"
                else: 
                    s_1[i] = "0"
                result_count_1 += 1

            if s_2[i] == s_2[i - 1]: 
                if s_2[i] == "0": 
                    s_2[i] = "1"
                else: 
                    s_2[i] = "0"
                result_count_2 += 1

        return min(result_count_1, result_count_2)

        
        