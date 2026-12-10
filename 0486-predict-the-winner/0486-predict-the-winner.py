class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        n = len(nums)
        dp = [[0] * n for _ in range(n)]

        # Base case
        for i in range(n):
            dp[i][i] = nums[i]
            
        for length in range(2, n + 1):
            for l in range(n - length + 1):
                r = l + length - 1

                pick_left = nums[l] - dp[l + 1][r]
                pick_right = nums[r] - dp[l][r - 1]

                dp[l][r] = max(pick_left, pick_right)

        return dp[0][n - 1] >= 0