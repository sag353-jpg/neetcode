class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        def k_works(piles, k):
            hours = 0
            for x in piles:
               hours = hours + -(-x // k)
            return hours <= h
        while l < r:
            k = (l + r) // 2
            if k_works(piles, k) == True:
                r = k
            elif k_works(piles, k) == False:
                l = k + 1
        return l



        

