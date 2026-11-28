from typing import List

class Solution:
    def maxOutput(self, n: int, edges: List[List[int]], price: List[int]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        order = []
        stack = [0]
        while stack:
            v = stack.pop()
            order.append(v)
            for c in adj[v]:
                if c != parent[v]:
                    parent[c] = v
                    stack.append(c)

        incl = [0] * n
        excl = [0] * n
        ans = 0
        for v in reversed(order):
            a, b = price[v], 0
            for c in adj[v]:
                if c == parent[v]:
                    continue
                ans = max(ans, a + excl[c], b + incl[c])
                a = max(a, incl[c] + price[v])
                b = max(b, excl[c] + price[v])
            incl[v], excl[v] = a, b
        return ans
