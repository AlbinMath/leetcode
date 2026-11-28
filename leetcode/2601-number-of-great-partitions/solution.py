from typing import List

class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        MOD = 10**9 + 7
        if sum(nums) < 2 * k:
            return 0

        dp = [0] * k
        dp[0] = 1
        for x in nums:
            for s in range(k - 1, x - 1, -1):
                dp[s] = (dp[s] + dp[s - x]) % MOD

        bad = sum(dp) % MOD
        return (pow(2, len(nums), MOD) - 2 * bad) % MOD
