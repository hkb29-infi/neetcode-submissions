class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height)-1

        water = 0

        maxL = height[left]
        maxR = height[right]

        while left < right:
            if maxL <= maxR:
                left += 1
                local = maxL - height[left]
                if local > 0:
                    water += local
                if height[left] > maxL:
                    maxL = height[left]
            else:
                right -= 1
                local = maxR - height[right]
                if local > 0:
                    water+= local
                if height[right] > maxR:
                    maxR = height[right]
        return water
