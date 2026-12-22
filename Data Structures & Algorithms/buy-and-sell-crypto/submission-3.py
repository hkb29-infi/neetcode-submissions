class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy = prices[0]
        profit = 0

        for p in prices:
            pro = p - minBuy

            profit = max(profit, pro)

            minBuy = min(minBuy, p)
        
        return profit
