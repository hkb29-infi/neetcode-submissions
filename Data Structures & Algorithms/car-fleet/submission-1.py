class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time = []

        for i in range(len(position)):
            dist = target - position[i]
            t = dist/speed[i]
        
            time.append(t)

        stack = []
        num = 0
        for t in time:
            while stack and stack[-1] <= t:
                stack.pop()
            stack.append(t)
            num+=1

        return num-1
        