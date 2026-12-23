class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if mid % 2 == 1:
                mid -= 1 # Turning the mid into even index
            
            if nums[mid] == nums[mid + 1]: #(even, odd)
                l = mid + 2
            
            else:
                r = mid 
        
        return nums[r]