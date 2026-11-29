import numpy as np

class Solution:
    def minSetBits(self, nums, k):
        n = len(nums)
        B = 17
        arr = np.array(nums, dtype=np.int64)
        m = n - k + 1
        xs = np.zeros(m, dtype=np.int64)
        for b in range(B):
            bits = (arr >> b) & 1
            pre = np.concatenate(([0], np.cumsum(bits)))
            xs |= ((pre[k:] - pre[:-k]) == k).astype(np.int64) << b
        if (xs == 0).any():
            return -1

        size = 1 << B
        sub = np.zeros(size, dtype=bool)
        sub[xs] = True
        for b in range(B):
            v = sub.reshape(-1, 2, 1 << b)
            v[:, 1, :] |= v[:, 0, :]

        valid = ~sub[::-1]
        valid[0] = False  # y must be positive

        idx = np.arange(size, dtype=np.int64)
        pc = np.zeros(size, dtype=np.int64)
        for b in range(B):
            pc += (idx >> b) & 1

        cand = pc[valid]
        return int(cand.min()) if cand.size else -1
