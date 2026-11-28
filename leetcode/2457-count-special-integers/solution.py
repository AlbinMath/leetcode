class Solution:
    def countSpecialNumbers(self, n: int) -> int:
        digits = list(map(int, str(n)))
        m = len(digits)

        def perm(a, b):
            r = 1
            for t in range(b):
                r *= a - t
            return r

        res = 0
        for L in range(1, m):
            res += 9 * perm(9, L - 1)

        used = set()
        for i, d in enumerate(digits):
            for x in range(1 if i == 0 else 0, d):
                if x not in used:
                    res += perm(10 - i - 1, m - i - 1)
            if d in used:
                break
            used.add(d)
        else:
            res += 1 
        return res
