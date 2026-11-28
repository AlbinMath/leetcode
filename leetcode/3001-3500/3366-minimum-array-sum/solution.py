from typing import List

class Solution:
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        INF = float('inf')
        dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
        dp[0][0] = 0

        for v in nums:
            opts = [(v, 0, 0), ((v + 1) // 2, 1, 0)]
            if v >= k:
                opts.append((v - k, 0, 1))
                both = (v - k + 1) // 2          # op2 then op1
                h = (v + 1) // 2
                if h >= k:
                    both = min(both, h - k)      # op1 then op2
                opts.append((both, 1, 1))

            new = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
            for a in range(op1 + 1):
                for b in range(op2 + 1):
                    cur = dp[a][b]
                    if cur == INF:
                        continue
                    for cost, da, db in opts:
                        na, nb = a + da, b + db
                        if na <= op1 and nb <= op2 and cur + cost < new[na][nb]:
                            new[na][nb] = cur + cost
            dp = new

        return min(min(row) for row in dp)
