class Solution:
    def findMin(self, nums: List[int]) -> int:
        l ,r = 0, len(nums) -1
        while l < r:
            mid = (l+r) // 2
            # this means that the min element lies in the right half
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[r]