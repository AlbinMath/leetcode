class Solution:
    def rob(self, nums, colors):
        rob, skip = nums[0], 0
        for i in range(1, len(nums)):
            if colors[i] != colors[i - 1]:
                new_rob = max(rob, skip) + nums[i]
            else:
                new_rob = skip + nums[i]
            skip = max(rob, skip)
            rob = new_rob
        return max(rob, skip)
