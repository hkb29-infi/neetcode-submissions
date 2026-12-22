class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m = 0
        for p in range(len(prices)):
            for j in range(p+1,len(prices)):
                m = max(prices[j] - prices[p],m)
        return m 