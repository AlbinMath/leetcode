class Solution:
    def maximumProduct(self, nums, m):
        n = len(nums)
        mx = float('-inf')
        mn = float('inf')
        ans = float('-inf')
        for j in range(m - 1, n):
            i = j - m + 1
            mx = max(mx, nums[i])
            mn = min(mn, nums[i])
            ans = max(ans, nums[j] * mx, nums[j] * mn)
        return ans
