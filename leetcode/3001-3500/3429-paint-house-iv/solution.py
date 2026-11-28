

class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        pairs = [(a, b) for a in range(3) for b in range(3) if a != b]
        dp = {(a, b): cost[0][a] + cost[n - 1][b] for a, b in pairs}
        for i in range(1, n // 2):
            new = {}
            for c, d in pairs:
                best = min(v for (a, b), v in dp.items() if a != c and b != d)
                new[(c, d)] = best + cost[i][c] + cost[n - 1 - i][d]
            dp = new
        return min(dp.values())
