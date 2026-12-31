class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def condition(divisor):
            return sum(math.ceil(num / divisor) for num in nums) <= threshold
        
        l, r = 1, max(nums)

        while l <= r:
            mid = (l + r) // 2

            if condition(mid):
                r = mid - 1
            
            else:
                l = mid + 1
        
        return l
