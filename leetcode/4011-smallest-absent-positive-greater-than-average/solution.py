class Solution:
    def smallestAbsent(self, nums):
        s = set(nums)
        x = max(1, sum(nums) // len(nums) + 1)
        while x in s:
            x += 1
        return x
