class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        res = 0
        for i, ch in enumerate(s):
            c = ord(ch) - 97
            res += (i - last[c]) * (n - i)
            last[c] = i
        return res
