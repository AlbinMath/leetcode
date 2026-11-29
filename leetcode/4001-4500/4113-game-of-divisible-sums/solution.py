class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n = len(nums)
        dp1 = 0  # dp[i + 1]
        dp2 = 0  # dp[i + 2]
        
        for i in range(n - 1, -1, -1):
            x = nums[i]
            best = x - dp1 if x % 3 == 0 else x + dp1
            
            if i + 1 < n:
                s = x + nums[i + 1]
                cand = s - dp2 if s % 3 == 0 else s + dp2
                if cand > best:
                    best = cand
                    
            dp2 = dp1
            dp1 = best
            
        return dp1
