class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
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
                    if not [nums[i], nums[l], nums[r]] in triplets:
                        triplets.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
        return triplets

