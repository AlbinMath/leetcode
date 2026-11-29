class Solution:
    def minimumDistance(self, nums):
        n = len(nums)
        p1 = [-1] * (n + 1)  
        p2 = [-1] * (n + 1) 
        ans = float('inf')
        for i, x in enumerate(nums):
            if p2[x] != -1:
                ans = min(ans, 2 * (i - p2[x]))
            p2[x] = p1[x]
            p1[x] = i
        return -1 if ans == float('inf') else ans
