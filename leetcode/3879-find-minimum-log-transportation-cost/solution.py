class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        return k * max(0, n - k) + k * max(0, m - k)
