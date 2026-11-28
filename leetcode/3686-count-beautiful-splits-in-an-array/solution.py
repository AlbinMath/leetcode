from typing import List

class Solution:
    def beautifulSplits(self, nums: List[int]) -> int:
        n = len(nums)

        z = [0] * n
        z[0] = n
        l = r = 0
        for i in range(1, n):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < n and nums[z[i]] == nums[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]

        res = 0
        nxt = [0] * (n + 2)
        for i in range(n - 1, 0, -1):
            cur = [0] * (n + 2)
            a_ok = z[i] >= i
            for j in range(n - 1, i, -1):
                if nums[i] == nums[j]:
                    cur[j] = nxt[j + 1] + 1
                length = j - i
                if (a_ok and length >= i) or (length <= n - j and cur[j] >= length):
                    res += 1
            nxt = cur
        return res
