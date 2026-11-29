from functools import lru_cache

class Solution:
    def countBalanced(self, low: int, high: int) -> int:

        @lru_cache(maxsize=None)
        def free(rem, diff, par):
            if rem == 0:
                return 1 if diff == 0 else 0
            total = 0
            for d in range(10):
                nd = diff + d if par == 0 else diff - d
                total += free(rem - 1, nd, par ^ 1)
            return total

        def f(N):
            if N < 10:
                return 0
            s = str(N)
            L = len(s)
            total = 0

            for ln in range(2, L):
                for d in range(1, 10):
                    total += free(ln - 1, d, 1)

            diff = 0
            for i, ch in enumerate(s):
                cd = int(ch)
                par = i & 1
                start = 1 if i == 0 else 0
                for d in range(start, cd):
                    nd = diff + d if par == 0 else diff - d
                    total += free(L - i - 1, nd, par ^ 1)
                diff = diff + cd if par == 0 else diff - cd
            if diff == 0:
                total += 1
            return total

        return f(high) - f(low - 1)
