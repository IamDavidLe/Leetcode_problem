class Solution:
    def satisfiesConditions(self, grid: List[List[int]]) -> bool:
        ROW = len(grid)
        COL = len(grid[0])
        
        for r in range(ROW):
            for c in range(COL):
                if r > 0 and grid[r][c] != grid[r - 1][c]:
                    return False
                if c > 0 and grid[r][c] == grid[r][c - 1]:
                    return False
                    
        return True
