from bisect import bisect_left, bisect_right

class Solution:
    def maxRevenue(self, positions, revenue, gap, boost):
        n = len(positions)
        P = [0] * (n + 1)
        for i in range(n):
            j = bisect_right(positions, positions[i] - gap)
            P[i + 1] = max(P[i], revenue[i] + P[j])

        S = [0] * (n + 2)
        for i in range(n - 1, -1, -1):
            j = bisect_left(positions, positions[i] + gap)
            S[i] = max(S[i + 1], revenue[i] + S[j])

        ans = P[n]
        for d in range(n):
            l = bisect_right(positions, positions[d] - 2 * gap)
            r = bisect_left(positions, positions[d] + 2 * gap)
            ans = max(ans, boost * revenue[d] + P[l] + S[r])
        return ans
