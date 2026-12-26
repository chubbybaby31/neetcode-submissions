class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        p1 = 0
        p2 = 0
        p3 = None

        while True:
            p1 = nums[p1]
            p2 = nums[nums[p2]]
            if p3 != None: p3 = nums[p3]
            if p1 == p2 and p3 == None: p3 = 0

            if p3 != None and nums[p1] == nums[p3]: return nums[p3]