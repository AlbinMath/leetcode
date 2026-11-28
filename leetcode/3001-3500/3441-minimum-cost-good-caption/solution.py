import numpy as np

class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        if n < 3:
            return ""
        INF = 10**9
        x = np.frombuffer(caption.encode(), dtype=np.uint8).astype(np.int64) - 97
        letters = np.arange(26, dtype=np.int64)

        H1 = np.full((n + 1, 26), INF, dtype=np.int64)
        H2 = np.full((n + 1, 26), INF, dtype=np.int64)
        H3 = np.full((n + 1, 26), INF, dtype=np.int64)
        H3[n] = 0

        for i in range(n - 1, -1, -1):
            cost = np.abs(x[i] - letters)
            m = (cost + H1[i + 1]).min()          
            H1[i] = np.minimum(cost + H2[i + 1], INF)
            H2[i] = np.minimum(cost + H3[i + 1], INF)
            H3[i] = np.minimum(np.minimum(cost + H3[i + 1], m), INF)

        start = np.abs(x[0] - letters) + H1[1]
        if start.min() >= INF:
            return ""
        c = int(np.argmin(start))   
        res = [c]
        r = 1
        for i in range(1, n):
            if r < 3:
                res.append(c)
                r += 1
                continue
            cost = np.abs(x[i] - letters)
            target = H3[i][c]
            cont = cost[c] + H3[i + 1][c]
            switch = cost + H1[i + 1]
            for ch in range(26):
                if ch == c:
                    if cont == target:
                        res.append(c)
                        break
                elif switch[ch] == target:
                    c = ch
                    res.append(c)
                    r = 1
                    break
        return "".join(chr(97 + v) for v in res)
