from typing import List

class Solution:
    def maxScoreIndices(self, nums: List[int]) -> List[int]:
        score = sum(nums)
        best = score
        res = [0]
        for i, x in enumerate(nums):
            score += 1 if x == 0 else -1
            if score > best:
                best = score
                res = [i + 1]
            elif score == best:
                res.append(i + 1)
        return res
