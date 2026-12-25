class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        sorted_num = sorted(nums, reverse = True)
        for i in range(1, len(sorted_num)):
            if sorted_num[0] < sorted_num[i] * 2:
                return -1
        
        return nums.index(sorted_num[0])
