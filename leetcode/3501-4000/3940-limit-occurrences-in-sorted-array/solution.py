class Solution:
    def limitOccurrences(self, nums, k):
        w = 0
        for x in nums:
            if w < k or nums[w - k] != x:
                nums[w] = x
                w += 1
        return nums[:w]
