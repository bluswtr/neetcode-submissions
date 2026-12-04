class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # loop through entire matrix
        # If it's a 1, dfs flood fill with X, count + 1
        # If it's a X or 0, skip

        count = 0
        n, m = len(grid), len(grid[0])

        def dfsFill(row, col):
            if row < 0 or row >= n or col < 0 or col >= m:
                return
                
            if grid[row][col] == "1":
                grid[row][col] = "X"
                dfsFill(row-1,col)
                dfsFill(row+1,col)
                dfsFill(row,col-1)
                dfsFill(row,col+1)
            return

        for r in range(0,n):
            for c in range(0,m):
                if grid[r][c] == "1":
                    # flood fill
                    dfsFill(r,c)
                    count += 1


        return count
