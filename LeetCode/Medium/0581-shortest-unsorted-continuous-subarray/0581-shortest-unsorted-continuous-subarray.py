class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        completed_nums = sorted(nums)
        first, last = None, None
        for i in range(len(nums)):
            if first is None and nums[i] != completed_nums[i]:
                first = i
            
            if first is not None and nums[i] != completed_nums[i]:
                last = i
        
        return last - first + 1 if first is not None else 0