class Solution:
    def findMirrorException(self, nums):
        s = set(nums)
        for x in nums:
            if int(str(x)[::-1]) not in s:
                return x
        return -1
