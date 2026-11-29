class Solution:
    def minOperations(self, nums1, nums2):
        n = len(nums1)
        t = nums2[n]
        base = 0
        extra = float('inf')
        for a, b in zip(nums1, nums2):
            base += abs(a - b)
            lo, hi = min(a, b), max(a, b)
            if lo <= t <= hi:
                d = 0
            else:
                d = min(abs(lo - t), abs(hi - t))
            if d < extra:
                extra = d
        return base + extra + 1
