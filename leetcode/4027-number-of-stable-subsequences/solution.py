class Solution:
    def countStableSubsequences(self, nums):
        MOD = 10**9 + 7
        dp = [[0, 0], [0, 0]]
        for x in nums:
            p = x & 1
            q = 1 - p
            new1 = (1 + dp[q][0] + dp[q][1]) % MOD
            new2 = dp[p][0]
            dp[p][0] = (dp[p][0] + new1) % MOD
            dp[p][1] = (dp[p][1] + new2) % MOD
        return (dp[0][0] + dp[0][1] + dp[1][0] + dp[1][1]) % MOD
