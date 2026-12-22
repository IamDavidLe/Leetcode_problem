class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        prefix = 0
        count = 0
        seen = {0 : 1}

        for num in nums:
            prefix += num
            remainder = prefix % k

            count += seen.get(remainder, 0)
            seen[remainder] = 1 + seen.get(remainder, 0)
        
        return count