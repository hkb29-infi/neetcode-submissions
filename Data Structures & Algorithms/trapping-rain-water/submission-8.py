class Solution:
    def trap(self, height: List[int]) -> int:
        
        water = 0
        for index, h in enumerate(height):
            leftmax = h
            rightmax = h

            for i in range(0, index):
                leftmax = max(leftmax, height[i])
            
            for j in range(index+1, len(height)):
                rightmax = max(rightmax, height[j])
            
            if leftmax == h or rightmax == h:
                continue
            
            water += (min(rightmax, leftmax) - h)
        return water
