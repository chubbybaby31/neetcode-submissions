class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) == 1: return -(-piles[0] // h)
        maxTime = 0
        for p in piles:
            maxTime = max(maxTime, p)
        left = 1
        right = maxTime
        mid = (right - left) // 2
        minTime = None

        while left <= right:
            time = self.calculateTime(piles, mid)
            print(left, mid, right, time)
            if time > h: left = mid + 1
            elif time < h: 
                right = mid - 1
                minTime = mid
            else: 
                minTime = mid
                right = mid - 1
            mid = (right - left) // 2 + left
        
        return minTime
    
    def calculateTime(self, piles, rate):
        time = 0
        for p in piles: time += -(-p // rate)
        return time
        