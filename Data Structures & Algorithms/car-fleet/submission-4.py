class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sortnum = sorted(zip(position, speed))
        stack = []
        num = len(speed)
        for p, s in sortnum:
            t = (target - p)/s
            while stack and stack[-1] <= t:
                num-= 1
                stack.pop()
            stack.append(t)
        return len(stack)