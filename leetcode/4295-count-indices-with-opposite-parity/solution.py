class Solution:
    def countOppositeParity(self, nums):
        n = len(nums)
        cnt = [0, 0]  
        ans = [0] * n
        for i in range(n - 1, -1, -1):
            p = nums[i] & 1
            ans[i] = cnt[1 - p]
            cnt[p] += 1
        return ans
