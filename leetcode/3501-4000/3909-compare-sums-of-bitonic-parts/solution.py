class Solution:
    def compareBitonicSums(self, nums) -> int:
        p = nums.index(max(nums))
        asc = sum(nums[:p + 1])
        desc = sum(nums[p:])
        if asc > desc:
            return 0
        if desc > asc:
            return 1
        return -1
