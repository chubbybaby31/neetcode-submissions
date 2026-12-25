class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2 
        if len(A) > len(B): A, B = B, A
        total = len(A) + len(B)
        half = total // 2

        l, r = 0, len(A) - 1
        while True:
            m = (l + r) // 2
            k = half - m - 2

            A_left = A[m] if m >= 0 else -float('inf')
            A_right = A[m + 1] if m + 1 < len(A) else float('inf')
            B_left = B[k] if k >= 0 else -float('inf')
            B_right = B[k + 1] if k + 1 < len(B) else float('inf')

            if A_left <= B_right and B_left <= A_right:
                if total % 2:
                    return min(A_right, B_right)
                return (max(A_left, B_left) + min(A_right, B_right)) / 2
            elif A_left > B_right: r = m - 1
            elif B_left > A_right: l = m + 1



    


