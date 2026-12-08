#at each amount, check the previous minimum coin that needed for a specific amount, add +1 into that value
# because we use a coin c in the available coins to get to that point
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for a in range(amount + 1):
            for c in coins:
                if a >= c:
                    dp[a] = min(dp[a], 1 + dp[a - c])

        return -1 if dp[amount] == float('inf') else dp[amount] 