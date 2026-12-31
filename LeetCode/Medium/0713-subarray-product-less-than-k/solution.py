class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0

        l, r = 0, 0
        prefix = 1
        count = 0
        while r < len(nums):
            prefix *= nums[r]
            while prefix >= k:
                prefix //= nums[l] # if one element is larger than the k, it will cancel itself
                l += 1
            
            count += r - l + 1
            r += 1
            
        return count
