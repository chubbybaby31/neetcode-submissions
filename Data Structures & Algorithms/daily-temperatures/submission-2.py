class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0]
        output = [0] * len(temperatures)
        for i in range(1, len(temperatures)):
            while len(stack) > 0 and temperatures[i] > temperatures[stack[-1]]:
                index = stack.pop()
                output[index] = i - output[index]
            stack.append(i)
            output[i] = i
        for index in stack:
            output[index] = 0
        return output
