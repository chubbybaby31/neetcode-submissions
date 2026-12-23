class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        curr_max = float('inf') * -1
        for i in range(k):
            curr_max = max(nums[i], curr_max)
        
        lp = 0
        rp = k - 1
        output = []
        while rp < len(nums) - 1:
            output.append(curr_max)
            rp += 1
            lp += 1
            if nums[rp] >= curr_max: curr_max = nums[rp]
            elif nums[lp - 1] == curr_max:
                curr_max = float('inf') * -1
                for i in range(k):
                    curr_max = max(nums[i + lp], curr_max)
        
        output.append(curr_max)
        
        return output
                
