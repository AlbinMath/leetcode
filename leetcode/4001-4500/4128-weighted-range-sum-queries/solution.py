class Solution:
    def rangeWeightedSum(self, nums, queries):
        n = len(nums)
        t1 = [0] * (n + 1)  # sum of nums[i]
        t2 = [0] * (n + 1)  # sum of i * nums[i]

        def add(t, i, v):
            i += 1
            while i <= n:
                t[i] += v
                i += i & -i

        def pref(t, i):  # sum over [0, i)
            s = 0
            while i > 0:
                s += t[i]
                i -= i & -i
            return s

        # O(n) build
        for i, x in enumerate(nums):
            t1[i + 1] += x
            t2[i + 1] += i * x
        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                t1[j] += t1[i]
                t2[j] += t2[i]

        res = []
        for q in queries:
            if q[0] == 1:
                idx, val = q[1], q[2]
                d = val - nums[idx]
                if d:
                    nums[idx] = val
                    add(t1, idx, d)
                    add(t2, idx, d * idx)
            else:
                l, r = q[1], q[2]
                s1 = pref(t1, r + 1) - pref(t1, l)
                s2 = pref(t2, r + 1) - pref(t2, l)
                res.append(s2 - (l - 1) * s1)
        return res
