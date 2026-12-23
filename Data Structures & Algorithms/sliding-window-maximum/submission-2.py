from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque([nums[0]])
        for i in range(1, k):
            while len(dq) > 0 and nums[i] > dq[-1]:
                dq.pop()
            dq.append(nums[i])
        
        output = [dq[0]]
        
        i = k
        while i < len(nums):
            if nums[i - k] == dq[0]: dq.popleft()
            while len(dq) > 0 and nums[i] > dq[-1]:
                dq.pop()
            dq.append(nums[i])
            output.append(dq[0])
            i += 1
        
        return output

        


                
