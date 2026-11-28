class Solution:
    def longestPalindromicSubsequence(self, s: str, k: int) -> int:
        n = len(s)
        v = [ord(ch) - 97 for ch in s]

        zero = [0] * (k + 1)
        one = [1] * (k + 1)

        prev = [zero] * (n + 1)
        for i in range(n - 1, -1, -1):
            cur = [zero] * (n + 1)
            cur[i] = one
            for j in range(i + 1, n):
                diff = abs(v[i] - v[j])
                d = min(diff, 26 - diff)
                skip_i = prev[j]          
                skip_j = cur[j - 1]       
                inner = prev[j - 1] if j - 1 >= i + 1 else zero  
                row = [0] * (k + 1)
                for c in range(k + 1):
                    best = skip_i[c] if skip_i[c] > skip_j[c] else skip_j[c]
                    if d <= c:
                        t = 2 + inner[c - d]
                        if t > best:
                            best = t
                    row[c] = best
                cur[j] = row
            prev = cur
        return prev[n - 1][k]
