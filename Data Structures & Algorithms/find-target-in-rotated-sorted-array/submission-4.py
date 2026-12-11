class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(l, r, nums, target):
            while l <= r:
                mid = l + (r-l)//2
                if nums[mid] > target:
                    r = mid -1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    return mid
            return -1
        
        l, r = 0, len(nums) - 1
        while l < r:
            mid = l + (r- l)//2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        split_idx  = l
        res = max(binary_search(split_idx, len(nums) - 1, nums, target), binary_search(0, split_idx - 1, nums, target))
        return res