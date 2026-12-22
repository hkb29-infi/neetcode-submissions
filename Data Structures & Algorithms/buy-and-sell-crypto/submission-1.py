class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # m = 0
        # for p in range(len(prices)):
        #     for j in range(p+1,len(prices)):
        #         m = max(prices[j] - prices[p],m)
        # return m 
        left = 0
        right = 1
        m = 0
        while right < len(prices):
            if prices[left] > prices[right]:
                left = right
            else:
                m = max(m, prices[right]-prices[left])
            right+=1
        return m

