import heapq

class Solution:
    def earliestActivationTimes(self, n, edges, requiredSignals):
        adj = [[] for _ in range(n)]
        for u, v, d in edges:
            adj[u].append((v, d))

        ans = [-1] * n
        cnt = [0] * n
        ans[0] = 0
        heap = []
        for v, d in adj[0]:
            heapq.heappush(heap, (d, v))

        while heap:
            t, v = heapq.heappop(heap)
            if ans[v] != -1:
                continue
            cnt[v] += 1
            if cnt[v] >= requiredSignals[v]:
                ans[v] = t
                for w, d in adj[v]:
                    if ans[w] == -1:
                        heapq.heappush(heap, (t + d, w))
        return ans
