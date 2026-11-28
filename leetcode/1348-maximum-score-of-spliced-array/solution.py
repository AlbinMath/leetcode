from typing import List

class Solution:
    def maximumsSplicedArray(self, nums1: List[int], nums2: List[int]) -> int:
        def best(a, b):
            cur = top = 0
            for x, y in zip(a, b):
                cur = max(0, cur + y - x)
                top = max(top, cur)
            return sum(a) + top

        return max(best(nums1, nums2), best(nums2, nums1))
