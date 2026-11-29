class Solution:
    def maxAlternatingSum(self, nums, k):
        n = len(nums)
        M = max(nums)
        NEG = float('-inf')

        def make():
            return [NEG] * (M + 2)

        def upd(t, i, v):
            while i <= M:
                if t[i] < v:
                    t[i] = v
                i += i & -i

        def qry(t, i):
            r = NEG
            while i > 0:
                if t[i] > r:
                    r = t[i]
                i -= i & -i
            return r

        bd = make()  
        bu = make() 
        up = [0] * n
        down = [0] * n
        ans = NEG
        for i in range(n):
            j = i - k
            if j >= 0:
                upd(bd, nums[j], down[j])
                upd(bu, M + 1 - nums[j], up[j])
            v = nums[i]
            a = qry(bd, v - 1)
            b = qry(bu, M - v)
            up[i] = v + max(0, a)
            down[i] = v + max(0, b)
            ans = max(ans, up[i], down[i])
        return int(ans)
