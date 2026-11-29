class Solution:
    def maximumProfit(self, prices, k):
        NEG = float('-inf')
        dp = [[NEG] * 3 for _ in range(k + 1)]
        dp[0][0] = 0

        for p in prices:
            for j in range(k, 0, -1):
                dp[j][1] = max(dp[j][1], dp[j - 1][0] - p)
                dp[j][2] = max(dp[j][2], dp[j - 1][0] + p)
            for j in range(k, -1, -1):
                dp[j][0] = max(dp[j][0], dp[j][1] + p, dp[j][2] - p)

        return max(dp[j][0] for j in range(k + 1))
