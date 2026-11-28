from typing import List

class Solution:
    def minCost(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * (n + 3) for _ in range(n)]
        for i in range(n):
            for j in range(n, n + 3):
                dp[i][j] = nums[i]

        for j in range(n - 1, 0, -1):
            for i in range(j):
                if j == n - 1:
                    dp[i][j] = max(nums[i], nums[j])
                else:
                    a, b, c = nums[i], nums[j], nums[j + 1]
                    dp[i][j] = min(
                        max(a, b) + dp[j + 1][j + 2],
                        max(a, c) + dp[j][j + 2],
                        max(b, c) + dp[i][j + 2],
                    )
        return dp[0][1]
