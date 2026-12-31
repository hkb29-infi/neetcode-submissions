class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t.isalnum():
                stack.append(t)
            else:
                if stack[-1] and stack[-2]:
                    num2 = int(stack.pop())
                    num1 = int(stack.pop())

                    if t == '+':
                        stack.append(num1 + num2)
                    elif t == '-':
                        stack.append(num1 - num2)
                    elif t == '*':
                        stack.append(num1 * num2)
                    elif t == '/':
                        stack.append(num1 // num2)
        return stack[-1]