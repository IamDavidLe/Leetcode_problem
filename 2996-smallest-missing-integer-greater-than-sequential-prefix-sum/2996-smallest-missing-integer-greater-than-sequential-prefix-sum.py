class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_sum = nums[0]
        seen = set()
        for num in nums:
            seen.add(num)

        for i in range(1, n):
            if nums[i] - nums[i-1] == 1: 
                prefix_sum += nums[i]
            else:
                while prefix_sum in seen:
                    prefix_sum += 1
                break
        
        return prefix_sum if len(nums) > 1 else prefix_sum + 1