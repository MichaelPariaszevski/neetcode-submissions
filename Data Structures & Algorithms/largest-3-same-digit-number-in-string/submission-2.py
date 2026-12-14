class Solution:
    def largestGoodInteger(self, num: str) -> str:
        result: str = ""

        for i in range(len(num) - 2): 
            curr_result_int: int = int(result[0]) if result != "" else -1
            if num[i] == num[i + 1] and num[i + 1] == num[i + 2] and int(num[i]) > curr_result_int: 
                result = num[i: i + 3]

        return result 
        