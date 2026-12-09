"""
at each position i of the word
consider all word[:i] behind it, if word[:i] + word[i] can form a word in dictionary -> dp(i:)
maybe need a helper function to help the following: check if the current word can be splitted into words in dict?
basically if appear a word in dict: just run the helper function in the rest of the word ?
"""

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        word_set = set(wordDict)
        memo = {}

        def dfs(i):
            if i == len(s):
                return True

            if i in memo:
                return memo[i]

            # Iterate through possible ending positions j
            # Check whether s[i:j] is in word_set
            # Recursively evaluate the remaining suffix
            # Store the result before returning
            for j in range(i+1, len(s)+1):
                if s[i:j] in word_set:
                    if dfs(j):
                        memo[i] = True
                        return True
            # if none of the dfs return True
            memo[i] = False
            return False
        return dfs(0)