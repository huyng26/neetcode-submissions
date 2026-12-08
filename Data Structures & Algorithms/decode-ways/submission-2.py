"""
how to use DP for this problem?
number cannot be 0
if number from 1 to 9 -> OK
if number from 11 to 20 -> OK
at each position can only select atmost two pos(the current position and the position right next to it?)
for ab , a can be 1 -> 2, b can be 0->9 if a == 1, 0->6 if a == 2, a cant be 3
what could be the dp formula to found the exact results?, need to use recursion or not? 
at pos i, check the current value and the next value(to form a two digit number) -> if valid, move on, still need to track the remaining characters
that are left in the string s?
quite similar to house robber? decode the string using bottom up dp? dp(i) = dp(i-1) + dp(i-2)(this is because given an number, we can decide to merged it with the nprevious number or we can just )
"""
class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        dp[0] = 1
        for i in range(1, len(s) + 1):
            if s[i-1] != "0":
                dp[i] += dp[i-1]
            if i >= 2 and 10 <= int(s[i-2:i]) <= 26:
                dp[i] += dp[i-2]
        return dp[-1]
            

        

        