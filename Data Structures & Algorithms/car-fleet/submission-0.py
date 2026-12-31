class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time = set()

        for i in range(len(position)):
            dist = target - position[i]
            t = dist/speed[i]
        
            time.add(t)

        return len(time)
        