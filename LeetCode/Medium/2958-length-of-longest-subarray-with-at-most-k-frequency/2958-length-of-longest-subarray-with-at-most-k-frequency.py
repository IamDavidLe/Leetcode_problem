class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        count = {}
        l, r = 0, 0
        longest = 0
        while r < len(nums):           
            count[nums[r]] = count.get(nums[r], 0 ) + 1
            while count[nums[r]] > k:
                count[nums[l]] -= 1
                if count[nums[l]] == 0:
                    del count[nums[l]]
                l += 1
            
            longest = max(longest, r - l + 1)
            r += 1
            
        return longest