class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        def walk(a, b, steps):
            while True:
                if a < sx or b < sy:
                    return -1
                if a == sx and b == sy:
                    return steps
                if a == b:
                    if a == 0:
                        return -1
                    r1 = walk(0, a, steps + 1)
                    r2 = walk(a, 0, steps + 1)
                    cands = [r for r in (r1, r2) if r != -1]
                    return min(cands) if cands else -1
                if a > b:
                    if a >= 2 * b:
                        if a % 2:
                            return -1
                        a //= 2
                    else:
                        a -= b
                else:
                    if b >= 2 * a:
                        if b % 2:
                            return -1
                        b //= 2
                    else:
                        b -= a
                steps += 1

        return walk(tx, ty, 0)
