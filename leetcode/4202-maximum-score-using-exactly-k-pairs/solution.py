class Solution:
    def maxScore(self, nums1, nums2, k):
        n, m = len(nums1), len(nums2)
        NEG = float('-inf')
        prev = [[0] * (m + 1) for _ in range(n + 1)]  # t = 0
        for t in range(1, k + 1):
            cur = [[NEG] * (m + 1) for _ in range(n + 1)]
            for i in range(1, n + 1):
                a = nums1[i - 1]
                ci = cur[i]
                cim = cur[i - 1]
                pim = prev[i - 1]
                for j in range(1, m + 1):
                    best = cim[j]
                    if ci[j - 1] > best:
                        best = ci[j - 1]
                    cand = pim[j - 1] + a * nums2[j - 1]
                    if cand > best:
                        best = cand
                    ci[j] = best
            prev = cur
        return prev[n][m]
