class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        counter: int = 0

        for i in range(len(flowerbed)): 
            if flowerbed[i] == 1 or (i - 1 >= 0 and flowerbed[i - 1] == 1) or (i + 1 < len(flowerbed) and flowerbed[i + 1] == 1): 
                continue
            else: 
                flowerbed[i] = 1
                counter += 1

        return True if counter >= n else False

        
    # 1 0 0 0 0 1
    # 1 0 1 0 1 0 1 0 1