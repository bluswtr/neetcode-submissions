class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        count = 0
        n, m = len(grid), len(grid[0])

        def dfs(row,col):
            nonlocal count
            if row < 0 or row >= n or col < 0 or col >= m:
                return
            
            if grid[row][col] == 1:
                count += 1
                grid[row][col] = 0
                dfs(row + 1, col)
                dfs(row - 1, col)
                dfs(row, col + 1)
                dfs(row, col - 1)
            
            return

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 1:
                    dfs(r,c)
                    maxArea = max(maxArea,count)
                    count = 0

        return maxArea