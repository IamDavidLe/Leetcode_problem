class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        memo = {}
        def dp(i, total):
            if i == len(nums):
                return 1 if total == target else 0
            
            if (i, total) in memo:
                return memo[(i, total)]
            
            positive = dp(i + 1, total + nums[i])
            negative = dp(i + 1, total - nums[i])

            memo[(i, total)] = positive + negative
            return memo[(i, total)]
        
        return dp(0, 0)