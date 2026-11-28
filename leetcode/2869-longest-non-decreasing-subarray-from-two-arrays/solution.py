from typing import List

class Solution:
    def maxNonDecreasingLength(self, nums1: List[int], nums2: List[int]) -> int:
        a = b = best = 1
        for i in range(1, len(nums1)):
            na = nb = 1
            if nums1[i - 1] <= nums1[i]:
                na = max(na, a + 1)
            if nums2[i - 1] <= nums1[i]:
                na = max(na, b + 1)
            if nums1[i - 1] <= nums2[i]:
                nb = max(nb, a + 1)
            if nums2[i - 1] <= nums2[i]:
                nb = max(nb, b + 1)
            a, b = na, nb
            best = max(best, a, b)
        return best
