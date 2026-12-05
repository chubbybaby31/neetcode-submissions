class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [0]
        counter = 1
        output = [1] + [0] * (len(temperatures) - 1)
        for i in range(1, len(temperatures)):
            counter += 1
            while len(stack) > 0 and temperatures[i] > temperatures[stack[-1]]:
                index = stack.pop()
                output[index] = counter - output[index]
            stack.append(i)
            output[i] = counter
        for index in stack:
            output[index] = 0
        return output
