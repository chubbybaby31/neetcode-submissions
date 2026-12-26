class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s = sorted(nums)
        prev = None
        for n in s:
            if n == prev: return n
            prev = n