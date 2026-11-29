class Solution:
    def maxSubarraySum(self, nums, k):
        n = len(nums)
        NEG = float('-inf')

        def kadane(a):
            best = NEG
            cur = 0
            for x in a:
                cur = max(cur, 0) + x
                best = max(best, cur)
            return best

        def run(t):
            s0 = s1 = s2 = NEG
            best = NEG
            for x, tv in zip(nums, t):
                n0 = max(s0, 0) + x
                n1 = max(s1, s0, 0) + tv
                n2 = max(s1, s2) + x
                s0, s1, s2 = n0, n1, n2
                best = max(best, s1, s2)
            return best

        mul = [x * k for x in nums]
        div = [x // k if x >= 0 else -((-x) // k) for x in nums]
        ans = max(run(mul), run(div))
        if n >= 2:
            ans = max(ans, kadane(nums[:-1]), kadane(nums[1:]))
        return int(ans)
