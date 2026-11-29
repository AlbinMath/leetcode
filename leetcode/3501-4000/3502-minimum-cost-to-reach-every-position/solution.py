from typing import List

class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        res = []
        cur = float('inf')
        for c in cost:
            cur = min(cur, c)
            res.append(cur)
        return res
