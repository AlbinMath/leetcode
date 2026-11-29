class Solution:
    def minCost(self, n: int, colors: str, edges: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            
        # Iterative DFS to build parent pointers and post-order sequence
        parent = [-1] * n
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    stack.append(v)
                    
        sz = [1] * n
        clear = [0] * n
        keep = [0] * n
        
        for u in reversed(order):
            child_clear_sum = 0
            child_min_sum = 0
            for v in adj[u]:
                if v != parent[u]:
                    sz[u] += sz[v]
                    child_clear_sum += clear[v]
                    child_min_sum += min(clear[v], keep[v])
                    
            if colors[u] == 'R':
                clear[u] = sz[u] + child_clear_sum
                keep[u] = child_min_sum
            else:
                clear[u] = child_clear_sum
                keep[u] = sz[u] + child_min_sum
                
        base_clear = clear[0]
        ans = base_clear
        for u in range(n):
            cost = base_clear - clear[u] + keep[u]
            if cost < ans:
                ans = cost
                
        return ans
