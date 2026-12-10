"""
at each day, consider what?
at each day, can either buy: profit - prices[i], or sell: profit + prices[i]
if buy: dp[i] = profit - prices[i] + dp[i+2]
if not buy: dp[i] = profit + dp[i+1] 
because we need to track the profit, probably have to do a dfs(i, profit) here? start from profit(0, 0)
what is the base case? dp[1] = 0, only one day to buy and sell
can only go forward, cannot go backward to buy again? 
also need to track if the stock have been bought yet?
"""

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n == 1:
            return 0
        #should use memo to avoid exponent times
        memo = {} #store what in memo? the max profit that can be obtained.
        def dfs(i, bought):
            if i >= n:
                return 0
            if (i, bought) in memo:
                return memo[(i, bought)]
            if not bought:
                buy = -prices[i] + dfs(i+1, True)
                skip = dfs(i+1, False)
                ans = max(buy, skip)
            #at each position, either buy it, and move to the next state, 
            #or sell it, and move to state +2 
            # or you can just do nothing? not buy or anything, and move to the next state? 
            else:
                sell = prices[i] + dfs(i+2, False)
                skip = dfs(i+1, True)
                ans = max(sell, skip)
            memo[(i, bought)] = ans
            return ans

        return dfs(0, False)