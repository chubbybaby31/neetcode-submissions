class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        stack = [heights[0]]
        max_area = 0

        for h in heights[1:]:
            count = 0
            while len(stack) > 0 and h < stack[-1]:
                count += 1
                val = stack.pop()
                max_area = max(max_area, val*count)
            for i in range(count + 1):
                stack.append(h)
        return max_area
        