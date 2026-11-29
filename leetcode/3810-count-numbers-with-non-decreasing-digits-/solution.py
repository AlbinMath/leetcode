from math import comb

class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        MOD = 10**9 + 7

        def to_base(n):
            digits = []
            while n:
                digits.append(n % b)
                n //= b
            return digits[::-1]

        def f(n):
            if n <= 0:
                return 0
            d = to_base(n)
            m = len(d)
            total = 0

            for k in range(1, m):
                total += comb(k + b - 2, k)

            prev = 1
            ok = True
            for i in range(m):
                lo = prev
                for c in range(lo, d[i]):
                    rem = m - i - 1
                    total += comb(rem + b - c - 1, rem)
                if d[i] < prev:
                    ok = False
                    break
                prev = d[i]
            if ok:
                total += 1
            return total

        return (f(int(r)) - f(int(l) - 1)) % MOD
