from functools import lru_cache

class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def f(N):
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            L = len(digs)

            @lru_cache(maxsize=None)
            def go(pos, last, tight, started):
                if pos == L:
                    return 1 if started else 0
                hi = digs[pos] if tight else 9
                total = 0
                for d in range(hi + 1):
                    nt = tight and d == hi
                    if not started:
                        if d == 0:
                            total += go(pos + 1, 0, nt, False)
                        else:
                            total += go(pos + 1, d, nt, True)
                    elif abs(d - last) <= k:
                        total += go(pos + 1, d, nt, True)
                return total

            return go(0, 0, True, False)

        return f(r) - f(l - 1)
