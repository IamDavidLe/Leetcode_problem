class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_left = [0] * n 
        prefix_right = [0] * n
        
        for i in range(1, n):
            prefix_left[i] = prefix_left[i - 1] + nums[i - 1]
            
        for i in range(n - 2, -1, -1):
            prefix_right[i] = prefix_right[i + 1] + nums[i + 1]
            
        for i in range(n):
            if prefix_left[i] == prefix_right[i]:
                return i
                
        return -1
