class Solution:
    def maxSubgraphScore(self, n, edges, good):
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        w = [1 if g else -1 for g in good]
        parent = [-1] * n
        order = [0]
        seen = [False] * n
        seen[0] = True
        for u in order:
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    order.append(v)

        down = w[:]
        for u in reversed(order):
            p = parent[u]
            if p != -1 and down[u] > 0:
                down[p] += down[u]

        ans = [0] * n
        ans[0] = down[0]
        for u in order:
            p = parent[u]
            if p == -1:
                continue
            up = ans[p] - max(0, down[u])
            ans[u] = down[u] + max(0, up)
        return ans
