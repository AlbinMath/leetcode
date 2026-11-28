class Solution:
    def numberOfWays(self, corridor: str) -> int:
        MOD = 10**9 + 7
        seats = [i for i, c in enumerate(corridor) if c == 'S']
        m = len(seats)
        if m == 0 or m % 2 == 1:
            return 0

        res = 1
        for k in range(2, m, 2):
            res = res * (seats[k] - seats[k - 1]) % MOD
        return res
