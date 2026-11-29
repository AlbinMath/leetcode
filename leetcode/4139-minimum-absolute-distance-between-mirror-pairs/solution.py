class Solution:
    def minMirrorPairDistance(self, nums):
        last = {}
        ans = float('inf')
        for j, x in enumerate(nums):
            if x in last:
                ans = min(ans, j - last[x])
            last[int(str(x)[::-1])] = j
        return -1 if ans == float('inf') else ans
