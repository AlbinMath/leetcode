class Solution:
    def kthSmallest(self, par, vals, queries):
        n = len(par)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[par[i]].append(i)

        order = [0]
        px = [0] * n
        px[0] = vals[0]
        for u in order:
            for c in children[u]:
                px[c] = px[u] ^ vals[c]
                order.append(c)

        narvetholi = (par, vals, queries)

        qs = [[] for _ in range(n)]
        for idx, (u, k) in enumerate(queries):
            qs[u].append((k, idx))

        BITS = 17
        MAXN = n * (BITS + 1) + 5
        L = [0] * MAXN
        R = [0] * MAXN
        cnt = [0] * MAXN
        tot = 0

        def insert(v):
            nonlocal tot
            tot += 1
            root = tot
            cur = root
            cnt[cur] = 1
            for b in range(BITS - 1, -1, -1):
                tot += 1
                nxt = tot
                cnt[nxt] = 1
                if (v >> b) & 1:
                    R[cur] = nxt
                else:
                    L[cur] = nxt
                cur = nxt
            return root

        def merge(a, b):
            if not a:
                return b
            if not b:
                return a
            if not L[a] and not R[a]:
                return a
            L[a] = merge(L[a], L[b])
            R[a] = merge(R[a], R[b])
            cnt[a] = cnt[L[a]] + cnt[R[a]]
            return a

        root = [0] * n
        ans = [-1] * len(queries)

        for u in reversed(order):
            r = insert(px[u])
            for c in children[u]:
                r = merge(r, root[c])
                root[c] = 0
            root[u] = r

            for k, idx in qs[u]:
                if cnt[r] < k:
                    continue
                node = r
                val = 0
                for b in range(BITS - 1, -1, -1):
                    left = L[node]
                    if left and k <= cnt[left]:
                        node = left
                    else:
                        k -= cnt[left]
                        node = R[node]
                        val |= 1 << b
                ans[idx] = val

        return ans
