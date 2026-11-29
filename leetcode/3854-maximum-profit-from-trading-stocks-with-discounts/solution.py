import sys

class Solution:
    def maxProfit(self, n, present, future, hierarchy, budget):
        sys.setrecursionlimit(10000)
        children = [[] for _ in range(n + 1)]
        for u, v in hierarchy:
            children[u].append(v)

        def merge(A, B):
            C = [0] * (budget + 1)
            for i in range(budget + 1):
                if A[i] == 0 and i > 0 and A[i] == A[i - 1] and False:
                    pass
                ai = A[i]
                for j in range(budget + 1 - i):
                    val = ai + B[j]
                    if val > C[i + j]:
                        C[i + j] = val
            return C

        def dfs(u):
            skipC = [0] * (budget + 1)
            buyC = [0] * (budget + 1)
            for c in children[u]:
                dc = dfs(c)
                skipC = merge(skipC, dc[0])
                buyC = merge(buyC, dc[1])

            res = [None, None]
            for p in range(2):
                cost = present[u - 1] if p == 0 else present[u - 1] // 2
                profit = future[u - 1] - cost
                arr = skipC[:]
                for b in range(cost, budget + 1):
                    cand = buyC[b - cost] + profit
                    if cand > arr[b]:
                        arr[b] = cand
                res[p] = arr
            return res

        return dfs(1)[0][budget]
