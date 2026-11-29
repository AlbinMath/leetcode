class Solution:
    def minIncrease(self, n, edges, cost):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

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

        best = [0] * n
        ans = 0
        for u in reversed(order):
            mx = 0
            cnt_max = 0
            kids = 0
            for v in adj[u]:
                if v == parent[u]:
                    continue
                kids += 1
                if best[v] > mx:
                    mx = best[v]
                    cnt_max = 1
                elif best[v] == mx:
                    cnt_max += 1
            ans += kids - cnt_max
            best[u] = cost[u] + mx
        return ans
