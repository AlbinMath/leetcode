from typing import List

class Solution:
    def kthPalindrome(self, queries: List[int], intLength: int) -> List[int]:
        h = (intLength + 1) // 2
        start = 10 ** (h - 1)
        total = 9 * start
        odd = intLength % 2 == 1

        res = []
        for q in queries:
            if q > total:
                res.append(-1)
                continue
            half = str(start + q - 1)
            tail = half[-2::-1] if odd else half[::-1]
            res.append(int(half + tail))
        return res
