from typing import List

class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        n = len(nums)
        over = limit + 1                  
        if abs(k) > sum(nums):
            return -1

        rem = [0] * (n + 1)                  
        for i in range(n - 1, -1, -1):
            rem[i] = rem[i + 1] + nums[i]

        dp = {}
        for i, x in enumerate(nums):
            add = []
            for (par, s), prods in dp.items():
                ns = s + x if par == 0 else s - x
                if abs(ns - k) > rem[i + 1]: 
                    continue
                np_ = set()
                for p in prods:
                    q = p * x
                    np_.add(q if q <= limit else over)
                if np_:
                    add.append(((par ^ 1, ns), np_))
            if abs(x - k) <= rem[i + 1]:
                add.append(((1, x), {x if x <= limit else over}))
            for key, ps in add:
                if key in dp:
                    dp[key] |= ps
                else:
                    dp[key] = ps

        best = -1
        for par in (0, 1):
            ps = dp.get((par, k))
            if ps:
                good = [p for p in ps if p <= limit]
                if good:
                    best = max(best, max(good))
        return best
