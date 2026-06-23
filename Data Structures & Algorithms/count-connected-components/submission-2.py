class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        adj = {i: [] for i in range(n)}
        
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = set()

        def dfs(cur, prev):
            if cur in visited:
                return
            
            visited.add(cur)

            for nei in adj[cur]:
                dfs(nei, cur)
                
            
            return

        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i, -1)
                res += 1
            
        return res

