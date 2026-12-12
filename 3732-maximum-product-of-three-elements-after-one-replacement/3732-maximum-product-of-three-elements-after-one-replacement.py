class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [abs(num) for num in nums]
        nums.sort()
        total = 1
        for _ in range(2):
            val = nums.pop()
            total *= val
        
        return total * 10 ** 5
        
