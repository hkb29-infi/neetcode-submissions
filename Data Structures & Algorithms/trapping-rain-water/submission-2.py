class Solution:
    def trap(self, height: List[int]) -> int:
        ma = float('-inf')
        premax = []
        for h in height:
            if ma > h:
                premax.append(ma)
            else:
                premax.append(float('-inf'))
            if h > ma:
                ma = h
        
        mi = float('-inf')
        sufmax = []
        for i in range(len(height)-1,-1,-1):
            if height[i] < mi:
                sufmax.append(mi)
            else:
                sufmax.append(float('-inf'))
            if height[i] > mi:
                mi = height[i]
        sufmax.reverse()
        water = 0
        
        for i, h in enumerate(height):
            if premax[i]==float('-inf') or sufmax[i] == float('-inf'):
                continue
            w = min(premax[i],sufmax[i]) - h

            water += w
        return water




