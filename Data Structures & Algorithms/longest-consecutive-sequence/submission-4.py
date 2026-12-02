class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        max_count = 0
        if len(nums) == 0: return 0
        for n in nums:
            if not n - 1 in set_nums:
                count = 1
                while n + count in set_nums:
                    count += 1
                max_count = max(count, max_count)
                
        return max_count
        