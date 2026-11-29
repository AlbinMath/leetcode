import numpy as np

class Solution:
    def maximumScore(self, nums, k):
        n = len(nums)
        s = nums.index(max(nums))
        NEG = -10**18

        def solve(arr):
            A = np.zeros(k + 1, dtype=np.int64)
            B = np.full(k + 1, NEG, dtype=np.int64)
            C = np.full(k + 1, NEG, dtype=np.int64)
            for x in arr:
                sh = np.empty(k + 1, dtype=np.int64)
                sh[0] = NEG
                sh[1:] = A[:-1]
                nA = np.maximum(A, np.maximum(B + x, C - x))
                nB = np.maximum(B, sh - x)
                nC = np.maximum(C, sh + x)
                A, B, C = nA, nB, nC
            return int(A[k])

        r1 = nums[s:] + nums[:s]          
        t = (s + 1) % n
        r2 = nums[t:] + nums[:t]          
        return max(solve(r1), solve(r2))
