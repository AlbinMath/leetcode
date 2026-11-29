class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        return sum(int(ch) for ch in str(n))
