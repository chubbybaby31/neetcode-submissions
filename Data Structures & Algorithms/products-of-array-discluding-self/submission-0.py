class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [nums[0]]
        for i in range(len(nums)):
            if i != 0:
                prefix.append(prefix[i-1]*nums[i])
        suffix = [0] * len(nums)
        suffix[-1] = nums[-1]
        for i in range(len(nums) -1, -1, -1):
            if i != len(nums) - 1:
                suffix[i] = suffix[i+1] * nums[i]

        output = []
        for i in range(len(nums)):
            prod = 1
            if i != 0:
                prod *= prefix[i - 1]
            if i != len(nums) - 1:
                prod *= suffix[i + 1]
            output.append(prod)
        return output
