from functools import lru_cache

class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digs = list(map(int, str(n)))[::-1]
        L = len(digs)

        @lru_cache(maxsize=None)
        def go(i, carry, aAct, bAct):
            if i == L:
                return 1 if (carry == 0 and not aAct and not bAct) else 0
            nd = digs[i]
            ra = range(1, 10) if aAct else (0,)
            rb = range(1, 10) if bAct else (0,)
            total = 0
            for da in ra:
                for db in rb:
                    s = da + db + carry
                    if s % 10 != nd:
                        continue
                    nc = s // 10
                    for na in ((True, False) if aAct else (False,)):
                        for nb in ((True, False) if bAct else (False,)):
                            total += go(i + 1, nc, na, nb)
            return total

        return go(0, 0, True, True)
