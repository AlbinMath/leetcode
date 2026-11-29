class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        base_sum = sum(nums)
        gains = []

        for num in nums:
            best = int("".join(sorted(str(num), reverse=True)))
            if best > num:
                gains.append(best - num)

        gains.sort(reverse=True)
        return base_sum + sum(gains[:k])
