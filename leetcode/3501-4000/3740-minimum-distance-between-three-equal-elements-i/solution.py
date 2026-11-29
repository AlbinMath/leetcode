from collections import defaultdict

class Solution:
    def minimumDistance(self, nums):
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        ans = float('inf')
        for idx in pos.values():
            for t in range(len(idx) - 2):
                ans = min(ans, 2 * (idx[t + 2] - idx[t]))
        return -1 if ans == float('inf') else ans
