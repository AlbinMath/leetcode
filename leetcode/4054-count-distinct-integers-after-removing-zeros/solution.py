class Solution:
    def countDistinct(self, n: int) -> int:
        s = str(n)
        L = len(s)
        total = sum(9 ** k for k in range(1, L))
        for i, ch in enumerate(s):
            d = int(ch)
            if d == 0:
                return total
            total += (d - 1) * 9 ** (L - i - 1)
        return total + 1
