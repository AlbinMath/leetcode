class Solution:
    def minCost(self, nums):
        n = len(nums)
        ans = float('inf')
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[i]:
                j += 1
            if j >= 1 and i <= n - 2:
                ans = min(ans, nums[i] * (i + (n - 1 - j)))
            i = j + 1
        return ans
