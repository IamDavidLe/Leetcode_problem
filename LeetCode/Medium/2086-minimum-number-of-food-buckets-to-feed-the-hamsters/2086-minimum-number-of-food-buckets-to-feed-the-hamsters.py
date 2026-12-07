class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        inf = float("inf")

        dp = [[inf] * 3 for _ in range(n + 1)]
        dp[0][0] = 0

        for i in range(n):
            if hamsters[i] == ".":
                # Không đặt bucket
                dp[i+1][0] = min(dp[i][0], dp[i][1])

                # Đặt bucket
                dp[i+1][1] = min(dp[i]) + 1

            else:
                # Hamster được cho ăn từ bên trái
                dp[i+1][0] = dp[i][1]

                # Hamster cần bucket bên phải
                dp[i+1][2] = dp[i][0]

        ans = min(dp[n][0], dp[n][1])

        return ans if ans != inf else -1
        