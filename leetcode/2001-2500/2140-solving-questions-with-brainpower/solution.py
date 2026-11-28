from typing import List

class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            points, brain = questions[i]
            nxt = min(n, i + brain + 1)
            dp[i] = max(dp[i + 1], points + dp[nxt])
        return dp[0]
