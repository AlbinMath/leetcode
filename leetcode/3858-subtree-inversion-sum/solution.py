class Solution:
    def subtreeInversionSum(self, edges, nums, k):
        n = len(nums)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        order = []
        stack = [0]
        seen = [False] * n
        seen[0] = True
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    stack.append(v)

        dp = [None] * n
        children = [[] for _ in range(n)]
        for v in range(1, n):
            pass
        for u in range(n):
            if parent[u] != -1:
                children[parent[u]].append(u)

        for u in reversed(order):
            cur = [[0] * (k + 1) for _ in range(2)]

            for s in range(2):
                val = nums[u] if s == 0 else -nums[u]
                inv_children = 0
                for c in children[u]:
                    inv_children += dp[c][s ^ 1][1]

                for d in range(1, k + 1):
                    nd = min(d + 1, k)
                    keep = val
                    for c in children[u]:
                        keep += dp[c][s][nd]
                    best = keep
                    if d == k:
                        best = max(best, -val + inv_children)
                    cur[s][d] = best

            dp[u] = cur
            for c in children[u]:
                dp[c] = None

        return dp[0][0][k]
