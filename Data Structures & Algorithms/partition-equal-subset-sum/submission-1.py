"""
1 2 3 4 5 6 7, sum = 28, tgt = 14

for each pos i, what to do? tgt - nums[i] not guarantee always found an element satisfy that?
Does the elements in the subset has to be consecutive -> probably not? 
how do we partition it? how to decide which elements belong to which?
could there be repetitive numbers here?

"""
from collections import defaultdict
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        n = len(nums)
        memo = {}
        tgt = sum(nums) // 2
        def dfs(i, curr):
            # base cases
            if curr == tgt:
                return True
            # out of index
            if i >= n:
                return False
            # larger than target
            if curr > tgt:
                return False
            #memoization
            if (i, curr) in memo:
                return memo[(i, curr)]
            #at each index, either take it or leave it, and move to the next index
            if dfs(i+1, nums[i] + curr) or dfs(i+1, curr):
                memo[(i, curr)] = True
                return True
            memo[(i, curr)] = False
            return False
        return dfs(0, 0)

