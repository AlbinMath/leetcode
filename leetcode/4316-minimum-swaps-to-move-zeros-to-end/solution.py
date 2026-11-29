class Solution:
    def minimumSwaps(self, nums):
        n = len(nums)
        z = nums.count(0)
        return sum(1 for x in nums[:n - z] if x == 0)
