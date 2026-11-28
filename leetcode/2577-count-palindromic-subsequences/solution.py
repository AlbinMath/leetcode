class Solution:
    def countPalindromes(self, s: str) -> int:
        MOD = 10**9 + 7
        d = [int(c) for c in s]
        n = len(d)
        pre = [[0] * 10 for _ in range(10)]
        suf = [[0] * 10 for _ in range(10)]
        cnt_pre = [0] * 10
        cnt_suf = [0] * 10
        for x in reversed(d):
            for b in range(10):
                suf[x][b] += cnt_suf[b]
            cnt_suf[x] += 1
        res = 0
        for x in d:
            cnt_suf[x] -= 1
            for b in range(10):
                suf[x][b] -= cnt_suf[b]
            total = 0
            for a in range(10):
                for b in range(10):
                    total += pre[a][b] * suf[b][a]
            res = (res + total) % MOD
            for a in range(10):
                pre[a][x] += cnt_pre[a]
            cnt_pre[x] += 1
        return res
