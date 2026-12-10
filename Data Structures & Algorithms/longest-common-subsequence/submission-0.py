"""
does this one similar to LIS?(Longest increasing sequence) ??
probably have to solve in O(n^2), dp[i, j] = 
base case dp[0, j] = 1 for j = 0 -> len(text2); dp[i, 0] = 1 for i = 0 -> len(text1)?
what condition to check if a character matched
need to keep the relative order of the words as well
base case is easy tho, need to find a case that guarantee both characters are not used 
when two character matched:)
"""
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n+1) for _ in range(m+1)]
        for i in range(m+1):
            dp[i][0] = 0
        for j in range(n+1):
            dp[0][j] = 0
        
        for i in range(1, m+1):
            for j in range(1, n+1):
                #if two character match, check the previous texts value that doesn't contain both text
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                #if not match, check the existing subsequence that already exists
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])

        return dp[m][n]