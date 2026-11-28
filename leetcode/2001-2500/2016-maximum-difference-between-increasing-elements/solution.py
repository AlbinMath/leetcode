from typing import List

class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        min_so_far = nums[0]
        best = -1
        for x in nums[1:]:
            if x > min_so_far:
                best = max(best, x - min_so_far)
            else:
                min_so_far = x
        return best
