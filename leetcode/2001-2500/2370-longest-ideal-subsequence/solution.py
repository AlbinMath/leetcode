class Solution:
    def longestIdealString(self, s: str, k: int) -> int:
        dp = [0] * 26
        for ch in s:
            x = ord(ch) - 97
            lo = max(0, x - k)
            hi = min(25, x + k)
            dp[x] = max(dp[lo:hi + 1]) + 1
        return max(dp)
