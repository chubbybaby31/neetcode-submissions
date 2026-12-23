class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) == 1: return -(-piles[0] // h)
        maxTime = 0
        for p in piles:
            maxTime = max(maxTime, p)
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2

            if self.calculateTime(piles, mid) > h:
                left = mid + 1
            else:
                right = mid

        return left
    
    def calculateTime(self, piles, rate):
        time = 0
        for p in piles: time += -(-p // rate)
        return time
        