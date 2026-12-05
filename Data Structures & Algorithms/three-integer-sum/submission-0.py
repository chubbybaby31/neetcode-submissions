class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets_set = set()
        nums = sorted(nums)
        for i in range(len(nums) - 1):
            target = 0 - nums[i]
            l = i + 1
            r = len(nums) - 1
            while l < r:
                total = nums[l] + nums[r]
                if total < target: l += 1
                elif total > target: r -= 1
                else: 
                    triplets_set.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
        
        triplets = []
        for trip in triplets_set:
            triplets.append([trip[0], trip[1], trip[2]])
        return triplets

