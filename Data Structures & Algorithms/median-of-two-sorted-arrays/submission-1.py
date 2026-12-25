class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        half = -(-(len(nums1) + len(nums2)) // 2) - 1

        def kth(rank):
            main = nums1 if len(nums1) <= len(nums2) else nums2
            comp = nums2 if main is nums1 else nums1
            for i in range(2):
                if i == 1: main, comp = comp, main

                left = max(0, rank - len(comp))
                right = min(len(main) - 1, rank)

                while left <= right:
                    mid = (left + right) // 2
                    k = rank - mid
                    candidate = main[mid]

                    lower = comp[k - 1] if k > 0 else float("-inf")
                    upper = comp[k] if k < len(comp) else float("inf")

                    if candidate < lower:
                        left = mid + 1
                    elif candidate > upper:
                        right = mid - 1
                    else:
                        return candidate

        if (len(nums1) + len(nums2)) % 2 == 1: return kth(half)
        return (kth(half) + kth(half+1)) / 2
    


