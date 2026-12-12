class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        longest = 0
        l, r = 0, 0
        count = {}
        while r < len(nums):
            if nums[r] == 0:
                count[nums[r]] = 1 + count.get(nums[r], 0)
                while count[nums[r]] > k:
                    if nums[l] == 0:
                        count[nums[l]] -= 1
                    l += 1
            
            longest = max(longest, r - l + 1)
            r += 1
        
        return longest
            
                