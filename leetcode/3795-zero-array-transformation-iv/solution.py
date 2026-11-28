
class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        if all(x == 0 for x in nums):
            return 0
        mask = [1] * n
        limits = [(1 << (x + 1)) - 1 for x in nums]
        for k, (l, r, v) in enumerate(queries, 1):
            for i in range(l, r + 1):
                mask[i] = (mask[i] | (mask[i] << v)) & limits[i]
            if all((mask[i] >> nums[i]) & 1 for i in range(n)):
                return k
        return -1
