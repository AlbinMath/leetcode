class Solution:
    def lexicographicallySmallestString(self, s: str) -> str:
        n = len(s)

        def adj(a, b):
            d = (ord(a) - ord(b)) % 26
            return d == 1 or d == 25

        can = [[False] * (n + 2) for _ in range(n + 2)]
        for i in range(1, n + 2):
            can[i][i - 1] = True  # empty ranges

        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n, 2):
                for k in range(i + 1, j + 1, 2):
                    if adj(s[i], s[k]) and can[i + 1][k - 1] and can[k + 1][j]:
                        can[i][j] = True
                        break

        dp = [""] * (n + 1)
        for i in range(n - 1, -1, -1):
            best = s[i] + dp[i + 1]
            for j in range(i + 1, n, 2):
                if can[i][j]:
                    cand = dp[j + 1]
                    if cand < best:
                        best = cand
            dp[i] = best

        return dp[0]
