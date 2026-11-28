from typing import List

class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        res = run = 0
        for x in nums:
            if x == 0:
                run += 1
                res += run
            else:
                run = 0
        return res
