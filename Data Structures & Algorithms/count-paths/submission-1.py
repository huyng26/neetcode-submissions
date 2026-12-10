#at each position (i, j), it depends on the pos(i-1, j) and (i, j-1)
# this is because we can only move down or right
# for the base case, if we only have 1 row or 1 column, there is only one way to reach the destination only.
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        for i in range(m):
            dp[i][0] = 1
        for j in range(n):
            dp[0][j] = 1
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        return dp[m-1][n-1]