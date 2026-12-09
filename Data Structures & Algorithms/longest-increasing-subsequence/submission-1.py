"""
probably need to maintain the max value of current subsequence? 
at each position, check if the current value > previous value or not i thi
-> if yes dp[i] = dp[i-1] + 1? longest subsequence of the
at a position we can either decide whether this element can be extend the subsequence, or it become 
the first element of the subsequence that we are looking for? 

how to track the previous subsequence? need to know the largest element of a subsequence to decide if
the current element can be added in to the sequence or not
"""
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * len(nums)
        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        # print(dp)
        return max(dp)