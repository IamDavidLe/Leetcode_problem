class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        res = max(nums[0] * nums[1] * nums[-1], nums[-2] * nums[-1] * nums[-3])
        return res
