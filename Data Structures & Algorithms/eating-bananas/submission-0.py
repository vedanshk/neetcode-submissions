import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        low = 1
        high = max(piles)
        min_till = 10000
        while low <= high:
            k = (low + high) // 2

            total  = 0 

            for p in piles:

                total =  total + math.ceil(p / k)
            
            print(total)

            if total > h:
                low = k+1
            else:
                high = k-1
        
        return low

                
