

class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        n = len(nums)
        res = 0
        for i, v in enumerate(nums):
            if i - k >= 0 and nums[i - k] >= v:
                continue
            if i + k < n and nums[i + k] >= v:
                continue
            res += v
        return res
