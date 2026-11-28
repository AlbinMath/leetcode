from typing import List

class Solution:
    def findKDistantIndices(self, nums: List[int], key: int, k: int) -> List[int]:
        n = len(nums)
        res = []
        start = 0
        for j, x in enumerate(nums):
            if x == key:
                lo = max(start, j - k)
                hi = min(n - 1, j + k)
                res.extend(range(lo, hi + 1))
                start = hi + 1
        return res
