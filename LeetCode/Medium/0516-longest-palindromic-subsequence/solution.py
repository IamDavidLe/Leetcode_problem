class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        m = len(s)
        grid = [[0] * m for _ in range(m)]

        for i in range(m):
            grid[i][i] = 1

        for dis in range(1, m):
            for l in range(m - dis):
                r = l + dis
                if s[l] == s[r]:
                    grid[l][r] = 2 + grid[l+1][r-1]
                else:
                    grid[l][r] = max(grid[l+1][r], grid[l][r-1])

        return grid[0][m-1]
