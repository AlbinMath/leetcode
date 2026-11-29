class Solution:
    def minDeletions(self, s, queries):
        n = len(s)
        a = [1 if c == 'A' else 0 for c in s]
        m = n - 1 
        tree = [0] * (m + 1)
        eq = [0] * max(m, 0)

        def add(i, v):
            i += 1
            while i <= m:
                tree[i] += v
                i += i & -i

        def pref(i):  
            res = 0
            while i > 0:
                res += tree[i]
                i -= i & -i
            return res

        for i in range(m):
            if a[i] == a[i + 1]:
                eq[i] = 1
                add(i, 1)

        res = []
        for q in queries:
            if q[0] == 1:
                j = q[1]
                a[j] ^= 1
                for i in (j - 1, j):
                    if 0 <= i < m:
                        new = 1 if a[i] == a[i + 1] else 0
                        if new != eq[i]:
                            add(i, new - eq[i])
                            eq[i] = new
            else:
                l, r = q[1], q[2]
                res.append(pref(r) - pref(l))  
        return res
