class Solution:
    def countSubstrings(self, s: str) -> int:
        cnt = [None] + [[0] * d for d in range(1, 10)]
        res = 0
        for ch in s:
            x = int(ch)
            for d in range(1, 10):
                old = cnt[d]
                new = [0] * d
                for r in range(d):
                    if old[r]:
                        new[(r * 10 + x) % d] += old[r]
                new[x % d] += 1
                cnt[d] = new
            if x:
                res += cnt[x][0]
        return res
