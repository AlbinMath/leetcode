class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            target = {}
            freq = {}
            k = 0
            satisfied = 0

            for j in range(i, n):
                x = nums[j]
                if x not in target:
                    k += 1
                    if k * (k + 1) // 2 > n - i:
                        break
                    target[x] = k
                    freq[x] = 1
                    if k == 1:
                        satisfied += 1
                else:
                    f = freq[x] + 1
                    t = target[x]
                    if f > t:
                        break
                    freq[x] = f
                    if f == t:
                        satisfied += 1

                if satisfied == k:
                    ans += 1

        return ans
