# O(M*N) time, O(1) additional space
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        def dfs(image, i, j, original, color):
            if i < 0 or j < 0 or i >= len(image) or j >= len(image[0]):
                return
            if image[i][j] != original or image[i][j] == color:
                return
            image[i][j] = color
            dfs(image, i+1, j, original, color)
            dfs(image, i-1, j, original, color)
            dfs(image, i, j+1, original, color)
            dfs(image, i, j-1, original, color)
        original = image[sr][sc]
        if original == color:
            return image
        dfs(image, sr, sc, original, color)
        return image
