class Solution:
    def finishTime(self, n, edges, baseTime):
        children = [[] for _ in range(n)]
        for u, v in edges:
            children[u].append(v)

        order = [0]
        for u in order:
            order.extend(children[u])

        fin = [0] * n
        for u in reversed(order):
            ch = children[u]
            if not ch:
                fin[u] = baseTime[u]
            else:
                lo = min(fin[c] for c in ch)
                hi = max(fin[c] for c in ch)
                fin[u] = hi + (hi - lo) + baseTime[u]
        return fin[0]
