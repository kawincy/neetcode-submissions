from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # bfs
        # one pass to count fresh and load q with rottens
        # bfs, but only add rotten oranges to the q. 
        # when the q is empty return the number of iterations
        # only count the iteration towards result if q is nonempty

        M = len(grid)
        N = len(grid[0])

        q = deque()
        fresh = 0
        minutes = 0

        for m in range(M):
            for n in range(N):
                if grid[m][n] == 0:
                    continue
                if grid[m][n] == 1:
                    fresh += 1
                if grid[m][n] == 2:
                    q.append((m, n))
        
        while q:
            for _ in range(len(q)):
                m, n = q.popleft()
                for x,y in {(m-1, n), (m+1, n), (m, n-1), (m, n+1)}:
                    if 0 <= x < M and 0 <= y < N:
                        if grid[x][y] == 1:
                            grid[x][y] = 2
                            fresh -= 1
                            q.append((x,y))
            if q: 
                minutes += 1

        return minutes if fresh == 0 else -1

        