class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        pro = prices[0]
        profit = 0
        max_pro = 0
        n = len(prices)

        for i in range(n):
            if prices[i] < pro:
                pro = prices[i]
            else:
                profit = prices[i] - pro
                max_pro = max(max_pro, profit)
        
        return max_pro