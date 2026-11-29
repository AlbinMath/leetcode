class Solution:
    def countDominantElements(self, nums):
        n = len(nums)
        ans = 0
        for i in range(n):
            nb = []
            if i > 0:
                nb.append(nums[i - 1])
            if i < n - 1:
                nb.append(nums[i + 1])
            if not nb or nums[i] * len(nb) >= sum(nb):
                ans += 1
        return ans
