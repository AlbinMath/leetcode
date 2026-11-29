import numpy as np

class Solution:
    def minOperations(self, nums, k):
        n = len(nums)
        if k == 0:
            return 0
        if k > n // 2:
            return -1
        cost = []
        for i in range(n):
            m = max(nums[i - 1], nums[(i + 1) % n])
            cost.append(max(0, m + 1 - nums[i]))

        INF = 10**15

        def solve(cs, kk):
            A = np.full(kk + 1, INF, dtype=np.int64)
            A[0] = 0
            B = np.full(kk + 1, INF, dtype=np.int64)
            for c in cs:
                nA = np.minimum(A, B)
                nB = np.full(kk + 1, INF, dtype=np.int64)
                nB[1:] = A[:-1] + c
                A, B = nA, np.minimum(nB, INF)
            return int(min(A[kk], B[kk]))

        r1 = solve(cost[1:], k)
        r2 = cost[0] + solve(cost[2:n - 1], k - 1)
        ans = min(r1, r2)
        return -1 if ans >= INF else ans
