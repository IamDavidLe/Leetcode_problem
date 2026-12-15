class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        row, col = len(land), len(land[0])
        res = []
        for r in range(row):
            for c in range(col):
                if land[r][c] == 0:
                    continue
                if r > 0 and land[r-1][c] == 1:
                    continue
                if c > 0 and land[r][c-1] == 1:
                    continue
                

                bottom_r, bottom_c = r, c

                while bottom_r + 1 < row and land[bottom_r + 1][c] == 1:
                    bottom_r += 1
                
                while bottom_c + 1 < col and land[r][bottom_c + 1] == 1:
                    bottom_c += 1
                
                res.append([r, c, bottom_r, bottom_c])
            
        
        return res
