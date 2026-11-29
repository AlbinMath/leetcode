class Solution:
    def countValidSubsets(self, parent, nums, k):
        MOD = 10**9 + 7
        n = len(parent)

        def conv(A, B):
            C = [0] * k
            for i, a in enumerate(A):
                if a:
                    for j, b in enumerate(B):
                        if b:
                            C[(i + j) % k] = (C[(i + j) % k] + a * b) % MOD
            return C

        one = [0] * k
        one[0] = 1
        acc0 = [one[:] for _ in range(n)]
        acc1 = [one[:] for _ in range(n)]

        ans = 0
        for u in range(n - 1, -1, -1):
            f0 = acc0[u]
            s = nums[u] % k
            f1 = [0] * k
            base = acc1[u]
            for r in range(k):
                if base[r]:
                    f1[(r + s) % k] = (f1[(r + s) % k] + base[r]) % MOD
            if u == 0:
                ans = (f0[0] + f1[0] - 1) % MOD
            else:
                p = parent[u]
                tot = [(f0[r] + f1[r]) % MOD for r in range(k)]
                acc0[p] = conv(acc0[p], tot)
                acc1[p] = conv(acc1[p], f0)
        return ans
