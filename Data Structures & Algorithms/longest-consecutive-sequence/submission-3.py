class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starting = set()
        set_nums = set(nums)
        if len(nums) == 0: return 0
        for n in nums:
            if not n - 1 in set_nums:
                starting.add(n)

        max_count = 0
        for start in starting:
            count = 1
            while start + count in set_nums:
                count += 1
            max_count = max(count, max_count)
        return max_count
        