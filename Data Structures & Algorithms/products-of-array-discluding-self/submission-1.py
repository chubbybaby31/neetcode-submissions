class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        for i in range(len(nums)):
            if i != 0:
                prefix.append(prefix[i-1]*nums[i-1])


        suffix = nums[-1]
        for i in range(len(nums) -1, -1, -1):
            if i != len(nums) - 1:
                prefix[i] *= suffix
                suffix *= nums[i]
        return prefix
