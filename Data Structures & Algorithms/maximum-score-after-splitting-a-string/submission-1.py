class Solution:
    def maxScore(self, s: str) -> int:
        curr_count: int = 0

        if s[0] == "0": 
            curr_count += 1

        curr_count += s[1:].count("1")

        max_count: int = curr_count

        for i in range(1, len(s) - 1): 
            if s[i] == "1": 
                curr_count -= 1
            else: 
                curr_count += 1

            max_count = max(max_count, curr_count)

        return max_count
        