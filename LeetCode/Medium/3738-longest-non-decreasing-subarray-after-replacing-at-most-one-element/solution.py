class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Build left DP
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Build right DP
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Without replacement
        res = max(left)

        for i in range(n):

            # Connect to the left
            if i > 0:
                res = max(res, left[i - 1] + 1)

            # Connect to the right
            if i < n - 1:
                res = max(res, 1 + right[i + 1])

            # Connect both sides
            if 0 < i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    res = max(
                        res,
                        left[i - 1] + 1 + right[i + 1]
                    )

        return res
