class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        M = len(grid)
        N = len(grid[0])

        islands = 0
        for m in range(M):
            for n in range(N):
                if grid[m][n] == '1':
                    stack = [(m, n)]
                    while stack:
                        x, y = stack.pop()
                        grid[x][y] = '0'
                        for (i, j) in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
                            if 0 <= i < M and 0 <= j < N and grid[i][j] == '1':
                                stack.append((i, j))
                    islands += 1
        return islands


        