class Solution:
    def minOperations(self, word1: str, word2: str) -> int:
        n = len(word1)

        def calc(a, b):
            cnt = [[0] * 26 for _ in range(26)]
            res = 0
            for ca, cb in zip(a, b):
                if ca != cb:
                    x = ord(ca) - 97
                    y = ord(cb) - 97
                    if cnt[y][x] > 0:
                        cnt[y][x] -= 1    
                    else:
                        cnt[x][y] += 1
                        res += 1
            return res

        INF = float('inf')
        dp = [0] + [INF] * n
        for i in range(1, n + 1):
            for j in range(i):
                a = word1[j:i]
                b = word2[j:i]
                c = min(calc(a, b), 1 + calc(a[::-1], b))
                if dp[j] + c < dp[i]:
                    dp[i] = dp[j] + c
        return dp[n]
