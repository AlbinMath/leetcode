class Solution:
    def isTrionic(self, nums):
        n = len(nums)
        i = 0
        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1
        p = i
        if p == 0:
            return False

        while i + 1 < n and nums[i] > nums[i + 1]:
            i += 1
        q = i
        if q == p:
            return False

        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1
        return i > q and i == n - 1
