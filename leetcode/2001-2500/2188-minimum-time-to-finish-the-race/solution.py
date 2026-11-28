from typing import List

class Solution:
    def minimumFinishTime(self, tires: List[List[int]], changeTime: int, numLaps: int) -> int:
        INF = float('inf')
        max_run = min(numLaps, 18)

        best = [INF] * (max_run + 1)
        for f, r in tires:
            lap = f
            total = 0
            for x in range(1, max_run + 1):
                total += lap
                if lap > changeTime + f:
                    break
                if total < best[x]:
                    best[x] = total
                lap *= r

        dp = [INF] * (numLaps + 1)
        dp[0] = -changeTime
        for i in range(1, numLaps + 1):
            for x in range(1, min(i, max_run) + 1):
                if best[x] < INF:
                    dp[i] = min(dp[i], dp[i - x] + best[x] + changeTime)
        return dp[numLaps]
