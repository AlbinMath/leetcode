class Solution:
    def decimalRepresentation(self, n: int):
        res = []
        p = 1
        while n:
            d = n % 10
            if d:
                res.append(d * p)
            n //= 10
            p *= 10
        return res[::-1]
