from typing import List

class Solution:
    def waysToReachTarget(self, target: int, types: List[List[int]]) -> int:
        MOD = 10**9 + 7
        dp = [0] * (target + 1)
        dp[0] = 1
        for count, marks in types:
            new = [0] * (target + 1)
            for s in range(target + 1):
                if dp[s] == 0:
                    continue
                for j in range(count + 1):
                    t = s + j * marks
                    if t > target:
                        break
                    new[t] = (new[t] + dp[s]) % MOD
            dp = new
        return dp[target]
