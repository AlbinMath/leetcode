class Solution:
    def countDigitOccurrences(self, nums, digit: int) -> int:
        d = str(digit)
        return sum(str(x).count(d) for x in nums)
