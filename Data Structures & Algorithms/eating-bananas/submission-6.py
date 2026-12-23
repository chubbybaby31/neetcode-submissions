class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) == 1: return -(-piles[0] // h)
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2
            time = 0
            for p in piles: time += -(-p // mid)
            if time > h:
                left = mid + 1
            else:
                right = mid

        return left
        