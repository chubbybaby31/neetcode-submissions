class Solution:
    def trap(self, height: List[int]) -> int:
        right_max = [0] * len(height)
        for i in range(len(height) -2, -1, -1):
            right_max[i] = max(height[i + 1], right_max[i + 1])
        
        water = 0
        left_max = 0
        for i in range(1, len(height)):
            left_max = max(left_max, height[i - 1])
            added_water = min(left_max, right_max[i]) - height[i]
            if added_water > 0: water += added_water
            
        return water
            
