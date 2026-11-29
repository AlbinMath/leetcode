class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        s = 2 * k + 1
        return ((n + s - 1) // s) * ((m + s - 1) // s)
