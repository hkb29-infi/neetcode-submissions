class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # left = 0
        # right = len(heights) - 1
        # best = 0
        # while left < right:
        #     h = max(heights[left],heights[right])
        #     w = right - left
        #     area = h * w
        #     if area
        #     best = max(best, h*w)

        best = 0

        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                h = min(heights[i], heights[j])
                w = j - i
                area = h * w

                best = max(best, area)
        return best

