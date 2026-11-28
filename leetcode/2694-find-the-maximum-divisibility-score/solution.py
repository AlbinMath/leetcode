
class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        return max(divisors, key=lambda d: (sum(x % d == 0 for x in nums), -d))
