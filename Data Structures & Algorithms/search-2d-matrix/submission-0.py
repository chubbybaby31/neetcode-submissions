class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        row_length = len(matrix[0])
        right = len(matrix) * row_length - 1
        mid = (right - left) // 2

        while left <= right:
            row = mid // row_length
            col = mid % row_length

            if matrix[row][col] < target: left = mid + 1
            elif matrix[row][col] > target: right = mid - 1
            else: return True
            mid = (right - left) // 2 + left
        
        return False
        