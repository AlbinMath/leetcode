

class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        suf = [0] * (n + 1)
        seen = set()
        for i in range(n - 1, -1, -1):
            seen.add(nums[i])
            suf[i] = len(seen)

        res = []
        pre = set()
        for i, x in enumerate(nums):
            pre.add(x)
            res.append(len(pre) - suf[i + 1])
        return res
