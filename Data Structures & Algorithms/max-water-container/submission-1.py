class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        best = 0
        while left < right:
            h = min(heights[left],heights[right])
            w = right - left
            area = h * w
            best = max(best, h*w)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1 
        return best
        # best = 0

        # for i in range(len(heights)):
        #     for j in range(i+1, len(heights)):
        #         h = min(heights[i], heights[j])
        #         w = j - i
        #         area = h * w

        #         best = max(best, area)
        # return best

