class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        n = len(nums)
        def dfs(i, remaining):
            #base cases, only return 1 if we use all the index in nums
            if i == n:
                if remaining == 0:
                    return 1
                else: 
                    return 0

            if (i, remaining) in memo:
                return memo[(i, remaining)]
            # at each index, can either + or - it
            # move to the next index after done that
            add = dfs(i+1, remaining - nums[i])
            subtract = dfs(i+1, remaining + nums[i])
            memo[(i, remaining)] = add + subtract
            return memo[(i, remaining)]

        return dfs(0, target)