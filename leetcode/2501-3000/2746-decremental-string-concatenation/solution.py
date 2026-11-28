from typing import List

class Solution:
    def minimizeConcatenatedLength(self, words: List[str]) -> int:
        dp = {(words[0][0], words[0][-1]): len(words[0])}
        for w in words[1:]:
            a, b, m = w[0], w[-1], len(w)
            nxt = {}
            for (f, l), L in dp.items():
                # join(str, w)
                key = (f, b)
                val = L + m - (1 if l == a else 0)
                if val < nxt.get(key, float('inf')):
                    nxt[key] = val
                # join(w, str)
                key = (a, l)
                val = L + m - (1 if b == f else 0)
                if val < nxt.get(key, float('inf')):
                    nxt[key] = val
            dp = nxt
        return min(dp.values())
