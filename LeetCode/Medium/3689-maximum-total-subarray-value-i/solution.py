class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        glob_Min, glob_Max = nums[0], nums[0]
        
        for num in nums:
            glob_Min = min(num, glob_Min)
            glob_Max = max(num, glob_Max)
        
        return k * (glob_Max - glob_Min)
