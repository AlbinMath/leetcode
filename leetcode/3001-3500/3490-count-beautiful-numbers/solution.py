from functools import lru_cache

class Solution:
    def beautifulNumbers(self, l: int, r: int) -> int:
        def f(N: int) -> int:
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            n = len(digs)

            @lru_cache(None)
            def dp(i, s, p, tight, started):
                if i == n:
                    return 1 if started and p % s == 0 else 0
                limit = digs[i] if tight else 9
                total = 0
                for d in range(limit + 1):
                    nt = tight and d == limit
                    if not started and d == 0:
                        total += dp(i + 1, 0, 1, nt, False)
                    else:
                        total += dp(i + 1, s + d, p * d, nt, True)
                return total

            res = dp(0, 0, 1, True, False)
            dp.cache_clear()
            return res

        return f(r) - f(l - 1)
