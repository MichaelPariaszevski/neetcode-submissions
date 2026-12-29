class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        val: int = tickets[k]

        result_count: int = 0

        for i in range(len(tickets)): 
            if i == k: 
                result_count += tickets[k]
            elif i < k: 
                if tickets[i] <= tickets[k]: 
                    result_count += tickets[i]
                else: 
                    result_count += tickets[k]
            else: 
                if tickets[i] < tickets[k]: 
                    result_count += tickets[i]
                else: 
                    result_count += tickets[k] - 1

        return result_count
        