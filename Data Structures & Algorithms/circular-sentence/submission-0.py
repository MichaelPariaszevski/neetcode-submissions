class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        words_arr: List[str] = sentence.split(" ")

        for i in range(len(words_arr) - 1): 
            if words_arr[i][-1] != words_arr[i + 1][0]: 
                return False

        if words_arr[-1][-1] != words_arr[0][0]: 
            return False
        else: 
            return True
