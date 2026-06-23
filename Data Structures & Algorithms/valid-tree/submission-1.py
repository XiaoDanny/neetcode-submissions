class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # adj list

        # from 0 run BFS check if there is a cycle (but make sure it's not previous) if visited = n

        adj = {x: [] for x in range(n)}

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        visited = set()

        def dfs(cur, prev):
            if cur in visited:
                return False
            visited.add(cur)
            for nei in adj[cur]:
                if nei != prev:
                    if not dfs(nei, cur):
                        return False
            
            return True

        if dfs(0, -1) and len(visited) == n:
            return True
        return False