class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_prod = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                val = (nums[i] - 1) * (nums[j] - 1)
                max_prod = max(max_prod, val)
        
        return max_prod