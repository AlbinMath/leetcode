class Solution:
    def minOperations(self, nums):
        seen = set()
        start = len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                break
            seen.add(nums[i])
            start = i
        return (start + 2) // 3
