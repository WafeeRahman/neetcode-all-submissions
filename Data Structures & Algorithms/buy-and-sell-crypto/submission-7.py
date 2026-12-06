class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        res = float('-inf')
        for r in range(len(prices)):
            if prices[r] - prices[l] < 0:
                l = r
            res = max(prices[r]-prices[l], res)
        return res
