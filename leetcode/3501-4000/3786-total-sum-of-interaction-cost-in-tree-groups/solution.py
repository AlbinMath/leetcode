class Solution:
    def interactionCosts(self, n, edges, group):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        G = 20
        tot = [0] * G
        cnt = [[0] * G for _ in range(n)]
        for i, g in enumerate(group):
            tot[g - 1] += 1
            cnt[i][g - 1] = 1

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

        ans = 0
        for u in reversed(order):
            p = parent[u]
            if p == -1:
                continue
            cu = cnt[u]
            cp = cnt[p]
            for g in range(G):
                c = cu[g]
                if c:
                    ans += c * (tot[g] - c)
                    cp[g] += c
        return ans
