class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == len(nums): return nums
        output = []

        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1

        for i in range(k):
            largest = None
            largest_val = 0
            for key in freq:
                if freq[key] >= largest_val:
                    largest = key
                    largest_val = freq[key]
            output.append(largest)
            del freq[largest]
        return output
        
