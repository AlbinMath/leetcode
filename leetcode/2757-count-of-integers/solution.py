from functools import lru_cache

class Solution:
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        MOD = 10**9 + 7

        def f(num: str) -> int:
            n = len(num)

            @lru_cache(None)
            def dp(i, s, tight):
                if s > max_sum:
                    return 0
                if i == n:
                    return 1 if s >= min_sum else 0
                limit = int(num[i]) if tight else 9
                total = 0
                for d in range(limit + 1):
                    total += dp(i + 1, s + d, tight and d == limit)
                return total % MOD

            return dp(0, 0, True)

        extra = 1 if min_sum <= sum(map(int, num1)) <= max_sum else 0
        return (f(num2) - f(num1) + extra) % MOD
