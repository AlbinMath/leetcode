from functools import lru_cache

class Solution:
    def countFancy(self, l: int, r: int) -> int:
        def is_good(x):
            d = list(map(int, str(x)))
            if len(d) == 1:
                return True
            inc = all(d[i] < d[i + 1] for i in range(len(d) - 1))
            dec = all(d[i] > d[i + 1] for i in range(len(d) - 1))
            return inc or dec

        sum_good = [is_good(s) if s > 0 else False for s in range(0, 140)]

        def f(N):
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            L = len(digs)

            @lru_cache(maxsize=None)
            def go(pos, s, last, st, tight, started):
                if pos == L:
                    if not started:
                        return 0
                    return 1 if (st != 3 or sum_good[s]) else 0
                hi = digs[pos] if tight else 9
                total = 0
                for d in range(hi + 1):
                    nt = tight and d == hi
                    if not started:
                        if d == 0:
                            total += go(pos + 1, 0, 0, 0, nt, False)
                        else:
                            total += go(pos + 1, d, d, 0, nt, True)
                    else:
                        if st == 0:
                            ns = 1 if d > last else (2 if d < last else 3)
                        elif st == 1:
                            ns = 1 if d > last else 3
                        elif st == 2:
                            ns = 2 if d < last else 3
                        else:
                            ns = 3
                        total += go(pos + 1, s + d, d, ns, nt, True)
                return total

            return go(0, 0, 0, 0, True, False)

        return f(r) - f(l - 1)
