class Solution:
    def maxDigitRange(self, nums):
        def rng(x):
            s = str(x)
            return int(max(s)) - int(min(s))

        r = [rng(x) for x in nums]
        m = max(r)
        return sum(x for x, v in zip(nums, r) if v == m)
