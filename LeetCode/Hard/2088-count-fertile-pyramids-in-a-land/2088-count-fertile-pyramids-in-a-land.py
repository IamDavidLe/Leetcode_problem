class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            res = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if grid[i][j] == 0:
                        continue

                    dp[i][j] = 1

                    if i < m - 1 and 0 < j < n - 1:
                        dp[i][j] += min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    res += dp[i][j] - 1

            return res

        return count(grid) + count(grid[::-1])