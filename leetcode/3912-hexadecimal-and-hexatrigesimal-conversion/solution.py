class Solution:
    def concatHex36(self, n: int) -> str:
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        def to_base(x, b):
            if x == 0:
                return "0"
            res = []
            while x:
                res.append(digits[x % b])
                x //= b
            return "".join(reversed(res))

        return to_base(n * n, 16) + to_base(n * n * n, 36)
