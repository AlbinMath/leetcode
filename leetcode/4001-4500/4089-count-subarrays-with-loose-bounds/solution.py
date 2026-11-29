class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        ans = 0
        streak = 0
        for num in nums:
            if minK <= num <= maxK:
                streak += 1
                ans += streak
            else:
                streak = 0
        return ans
