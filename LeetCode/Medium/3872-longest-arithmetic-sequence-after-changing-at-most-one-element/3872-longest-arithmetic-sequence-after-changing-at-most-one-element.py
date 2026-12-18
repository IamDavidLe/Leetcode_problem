class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        left = [1] * n
        right = [1] * n

        left[1] = 2
        right[n-2] = 2

        # Prefix DP
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2

        # Suffix DP
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2

        # Extend an existing arithmetic subarray
        ans = min(n, max(left) + 1)

        # Try connecting both sides
        for i in range(1, n-1):
            gap = nums[i+1] - nums[i-1]

            if gap % 2 != 0:
                continue

            d = gap // 2

            L = 1
            R = 1

            if i >= 2 and nums[i-1] - nums[i-2] == d:
                L = left[i-1]

            if i + 2 < n and nums[i+2] - nums[i+1] == d:
                R = right[i+1]

            ans = max(ans, L + 1 + R)

        return ans