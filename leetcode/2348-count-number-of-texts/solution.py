class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        MOD = 10**9 + 7
        n = len(pressedKeys)
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            c = pressedKeys[i - 1]
            max_run = 4 if c in "79" else 3
            k = 1
            while k <= max_run and i - k >= 0 and pressedKeys[i - k] == c:
                dp[i] += dp[i - k]
                k += 1
            dp[i] %= MOD
        return dp[n]
