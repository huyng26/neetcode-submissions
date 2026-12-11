"""
brute force may exceed time limit?
could use prefix product, but when dividing by 0 it may break? [-3, 0, 2] would be 0 / 0 if we want to get the last value as the max product?
how to solve the 0 thing here?

what about use both suffix and prefix?
a maximum array at index i could be either dp[i-1] * current, or it could be dp[i-1] and dp[i+1]? we dont know dp[i+1] yet?
also subarray need to be consecutive as well, its not like we can use the product of a nonconsecutive arrays elements here?

sol: need to keep track both min and max existing values, compare with current value to decide what could be the result
"""
class Solution:
    #kanade algorithm
    def maxProduct(self, nums: List[int]) -> int:
        n, res = len(nums), nums[0]
        current_max, current_min = nums[0], nums[0]
        for i in range(1, n):
            prev_max, prev_min = current_max, current_min
            current_max = max(nums[i], nums[i] * prev_max, nums[i] * prev_min)
            current_min = min(nums[i], nums[i] * prev_max, nums[i] * prev_min)
            res = max(res, current_max)
        return res
