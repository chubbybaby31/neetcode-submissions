class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []
        for t in tokens:
            if t.split('-')[-1].isnumeric():
                numbers.append(int(t))
            else:
                num1 = numbers.pop()
                num2 = numbers.pop()
                if t == "+":
                    numbers.append(num2 + num1)
                elif t == "-":
                    numbers.append(num2 - num1)
                elif t == "*":
                    numbers.append(num2 * num1)
                else: 
                    numbers.append(int(num2 / num1))
        return numbers.pop()
