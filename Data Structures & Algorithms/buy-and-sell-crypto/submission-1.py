class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i, j = 0, 0 
        res = 0 
        while j < len(prices):
            while prices[i] > prices[j]:
                i += 1
            res = max(res, prices[j] - prices[i])
            j += 1
        return res