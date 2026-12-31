class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            max_val = nums[i]
            min_val = nums[i]
            for j in range(i, len(nums)):
                max_val = max(max_val, nums[j])
                min_val = min(min_val, nums[j])
                total += max_val - min_val

        return total
