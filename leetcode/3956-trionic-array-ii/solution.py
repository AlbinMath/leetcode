class Solution:
    def maxSumTrionic(self, nums):
        NEG = float('-inf')
        a = b = c = NEG
        ans = NEG
        for i in range(1, len(nums)):
            prev, x = nums[i - 1], nums[i]
            if prev < x:
                na = max(a, prev) + x
                nc = max(c, b) + x
                nb = NEG
            elif prev > x:
                nb = max(b, a) + x
                na = NEG
                nc = NEG
            else:
                na = nb = nc = NEG
            a, b, c = na, nb, nc
            if c > ans:
                ans = c
        return int(ans)
