class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sortnum = sorted(zip(position, speed))
        stack = []
        for p, s in sortnum:
            t = (target - p)/s
            while stack and stack[-1] <= t:
                stack.pop()
            stack.append(t)
        return len(stack)