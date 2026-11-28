
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        M = 301
        dp = [[0] * M for _ in range(M)]
        ans = 1
        for x in nums:
            best = [1] * M  
            for v in range(1, M):
                if dp[v][0] == 0:
                    continue  
                d = abs(x - v)
                cand = dp[v][d] + 1
                if cand > best[d]:
                    best[d] = cand
            row = dp[x]
            for d in range(M - 1, -1, -1):
                if d + 1 < M and best[d + 1] > best[d]:
                    best[d] = best[d + 1]
                if best[d] > row[d]:
                    row[d] = best[d]
            ans = max(ans, row[0])
        return ans
