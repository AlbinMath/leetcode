from typing import List

class Solution:
    def countArrays(self, original: List[int], bounds: List[List[int]]) -> int:
        lo = float('-inf')
        hi = float('inf')
        for o, (u, v) in zip(original, bounds):
            lo = max(lo, u - o)
            hi = min(hi, v - o)
        return max(0, hi - lo + 1)
