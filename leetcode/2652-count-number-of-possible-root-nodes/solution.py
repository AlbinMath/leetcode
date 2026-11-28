from typing import List

class Solution:
    def rootCount(self, edges: List[List[int]], guesses: List[List[int]], k: int) -> int:
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        g = {u * n + v for u, v in guesses}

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

        cnt0 = sum((parent[v] * n + v) in g for v in range(1, n))

        correct = [0] * n
        correct[0] = cnt0
        res = 1 if cnt0 >= k else 0
        for v in order:
            if v == 0:
                continue
            p = parent[v]
            correct[v] = correct[p] - ((p * n + v) in g) + ((v * n + p) in g)
            if correct[v] >= k:
                res += 1
        return res
