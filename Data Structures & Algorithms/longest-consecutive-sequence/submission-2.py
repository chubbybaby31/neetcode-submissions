class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starting = set()
        seen = set()
        if len(nums) == 0: return 0
        for n in nums:
            if not n - 1 in seen:
                starting.add(n)
            if n + 1 in seen and n + 1 in starting:
                starting.remove(n + 1)
            seen.add(n)

        max_count = 0
        for start in starting:
            count = 1
            while start + count in seen:
                count += 1
            max_count = max(count, max_count)
        return max_count
        