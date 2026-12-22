class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.minstack:
            mini = min(val, self.minstack[-1])
        else:
            mini = val
        self.minstack.append(mini)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # mini = self.stack[0]
        # for i in self.stack:
        #     if i < mini:
        #         mini = i
        # return mini
        return self.minstack[-1]
