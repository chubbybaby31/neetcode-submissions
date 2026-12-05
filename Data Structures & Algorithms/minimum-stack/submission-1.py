class MinStack:

    def __init__(self):
        self.stack = []
        self.min_vals = []
        self.min_val = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min_val = min(val, self.min_val) if self.min_val != None else val
        self.min_vals.append(self.min_val)

    def pop(self) -> None:
        if len(self.stack) > 0:
            self.stack = self.stack[:-1]
            self.min_vals = self.min_vals[:-1]
            self.min_val = None if len(self.min_vals) == 0 else self.min_vals[-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_val
