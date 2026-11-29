import numpy as np

class Solution:
    def minOperations(self, nums):
        n = len(nums)
        if n < 3:
            return -1
        V = 2100
        INF = 10**12
        vals = np.arange(1, V + 1, dtype=np.int64)

        def build(arr):
            res = []
            prev = np.abs(arr[0] - vals)
            res.append(prev)
            for i in range(1, len(arr)):
                pm = np.minimum.accumulate(prev)
                shifted = np.empty(V, dtype=np.int64)
                shifted[0] = INF
                shifted[1:] = pm[:-1]
                cur = np.abs(arr[i] - vals) + shifted
                res.append(cur)
                prev = cur
            return res

        L = build(nums)
        R = build(nums[::-1])[::-1] 

        best = INF
        for p in range(1, n - 1):
            tot = L[p] + R[p] - np.abs(nums[p] - vals)
            best = min(best, int(tot.min()))
        return best if best < INF // 2 else -1
