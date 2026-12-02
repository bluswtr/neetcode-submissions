class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ogColor = image[sr][sc]
        if ogColor == color:
            return image

        # row, col lengths
        rowLen, colLen = len(image), len(image[0])

        def dfs(r, c):
            if r < 0 or r >= rowLen or c < 0 or c >= colLen:
                return
            if image[r][c] == ogColor:
                image[r][c] = color
            else:
                return image
            


            dfs(r, c - 1)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r + 1, c)

        dfs(sr, sc)
        return image