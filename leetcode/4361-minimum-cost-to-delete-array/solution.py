class Solution:
    def minCost(self, nums):
        n = len(nums)
        ans = nums[0] + nums[-1]
        mid = sorted(nums[1:n - 1])
        for i in range(0, len(mid) - 1, 2):
            s = mid[i] + mid[i + 1]
            if s >= 0:
                break
            ans += s
        return ans
