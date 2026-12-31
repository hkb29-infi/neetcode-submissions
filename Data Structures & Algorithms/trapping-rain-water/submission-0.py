class Solution:
    def trap(self, height: List[int]) -> int:

        left = len(height) //2
        right = len(height) //2
        best = 0
        while left >= 0 and right <= len(height):
            h = min(height[left],height[right])

            local = 0
            for i in range(left+1,right):
                local += (h-height[i])
            
            if local > 0:
                best = max(best, local)
            
            if height[left] > height[right]:
                right += 1
            else:
                left -= 1
        return best

