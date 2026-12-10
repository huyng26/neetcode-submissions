"""
at each amount, do what, consider all the coins and run dfs on it? 
at each amount we can easily consider all the coins though,
question is how to determine if a combinations of coins make up the amount?
probably use it to create a ... , what states we need to track though? amount?
"""
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        n = len(coins)
        def dfs(i, remaining):
            #base cases
            if remaining == 0:
                return 1
            if i >= n:
                return 0
            if remaining < 0:
                return 0
            #memoization
            if (i, remaining) in memo:
                return memo[(i, remaining)]
            #at each coin pos, either use it and stay
            #or skip the current coin and move to the next coin
            take = dfs(i, remaining - coins[i])
            skip = dfs(i+1,remaining)
            memo[(i, remaining)] = take + skip
            return memo[(i, remaining)]

        return dfs(0, amount)