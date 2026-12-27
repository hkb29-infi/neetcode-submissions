class MinStack:

    def __init__(self):
        self.stack = []
        self.minV = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.minV = val
        else:
            enc = val - self.minV
            self.stack.append(enc)

            if val < self.minV:
                self.minV = val
        

    def pop(self) -> None:
        if self.stack[-1] < 0:
            dc = self.minV - self.stack.pop()
            self.minV = dc
        else:
            self.stack.pop()

    def top(self) -> int:
        if self.stack[-1] < 0:
            return self.minV
        return self.stack[-1] + self.minV

    def getMin(self) -> int:
        return self.minV
        
