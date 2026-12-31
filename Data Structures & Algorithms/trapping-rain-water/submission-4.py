class Solution:
    def trap(self, height: List[int]) -> int:
        
        water = 0
        for index, h in enumerate(height):
            leftmax = 0
            rightmax = 0

            for i in range(0, index):
                leftmax = max(leftmax, height[i])
            
            for j in range(index, len(height)):
                rightmax = max(leftmax, height[j])
            
            # if leftmax == -1 or rightmax == -1:
            #     continue
            
            water += (min(rightmax, leftmax) - h)
        return water
