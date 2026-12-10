from collections import defaultdict
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {0:1}
        #rolling state dp, since state i only depends on state i+1
        for num in nums:
            new_dp = defaultdict(int)
            for total, count in dp.items():
                #update the possible value that can be reached
                new_dp[total + num] += count
                new_dp[total - num] += count
            dp = new_dp
        return dp.get(target,0)