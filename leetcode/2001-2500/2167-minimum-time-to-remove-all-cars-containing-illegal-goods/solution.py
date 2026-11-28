class Solution:
    def minimumTime(self, s: str) -> int:
        n = len(s)

        right = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            right[i] = min(right[i + 1] + (2 if s[i] == '1' else 0), n - i)

        res = right[0]  
        left = 0
        for i in range(1, n + 1):
            left = min(left + (2 if s[i - 1] == '1' else 0), i)
            res = min(res, left + right[i])
        return res
