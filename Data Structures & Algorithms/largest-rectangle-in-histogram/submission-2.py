class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [(0, heights[0])]
        max_area = 0

        for i in range(1, len(heights)):
            index = i
            while len(stack) > 0 and heights[i] < stack[-1][1]:
                val = stack.pop()
                max_area = max(max_area, val[1] * (i - val[0]))
                index = val[0]
            stack.append((index, heights[i]))
        
        while len(stack) > 0:
            val = stack.pop()
            max_area = max(max_area, val[1] * (len(heights) - val[0]))
        
        return max_area
        