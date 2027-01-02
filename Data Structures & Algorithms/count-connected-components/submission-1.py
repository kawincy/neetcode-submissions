class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build adjacency list
        # dfs and count number of times outer loop runs

        adj = {i: [] for i in range(n)}
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])

        visited = set()
        stack = []
        result = 0
        for i in range(n):
            if i in visited: 
                continue

            stack.append(i)
            visited.add(i)
            while stack:
                current = stack.pop()
                for j in adj[current]:
                    if j in visited: 
                        continue
                    stack.append(j)
                    visited.add(j)
            result += 1

        return result
            

        