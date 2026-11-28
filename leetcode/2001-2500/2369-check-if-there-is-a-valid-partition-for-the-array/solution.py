from typing import List

class Solution:
    def validPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(2, n + 1):
            if nums[i - 1] == nums[i - 2] and dp[i - 2]:
                dp[i] = True
            if i >= 3 and dp[i - 3]:
                a, b, c = nums[i - 3], nums[i - 2], nums[i - 1]
                if (a == b == c) or (a + 1 == b and b + 1 == c):
                    dp[i] = True
        return dp[n]
