class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        n, m = len(s), len(t)

        def pal_tables(x):
            L = len(x)
            start = [0] * (L + 1)   
            end = [0] * (L + 1)     
            for c in range(2 * L - 1):
                l = c // 2
                r = l + (c % 2)
                while l >= 0 and r < L and x[l] == x[r]:
                    l -= 1
                    r += 1
                l += 1
                r -= 1
                if r >= l:
                    ln = r - l + 1
                    if ln > start[l]:
                        start[l] = ln
                    if ln > end[r + 1]:
                        end[r + 1] = ln
            for i in range(1, L):
                if start[i - 1] - 2 > start[i]:
                    start[i] = start[i - 1] - 2
            for j in range(L - 1, 0, -1):
                if end[j + 1] - 2 > end[j]:
                    end[j] = end[j + 1] - 2
            return start, end

        ps, _ = pal_tables(s)
        _, pt = pal_tables(t)

        best = max(max(ps), max(pt))
        prev = [0] * (m + 1)
        for i in range(1, n + 1):
            cur = [0] * (m + 1)
            ch = s[i - 1]
            for j in range(m):
                if ch == t[j]:
                    x = prev[j + 1] + 1
                    cur[j] = x
                    cand = 2 * x + max(ps[i], pt[j])
                    if cand > best:
                        best = cand
            prev = cur
        return best
