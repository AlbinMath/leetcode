class Solution:
    def longestCommonPrefix(self, words):
        n = len(words)

        def lcp_of(a, b):
            m = min(len(a), len(b))
            k = 0
            while k < m and a[k] == b[k]:
                k += 1
            return k

        if n <= 1:
            return [0] * n

        lcp = [lcp_of(words[j], words[j + 1]) for j in range(n - 1)]

        pre = [0] * (n - 1)
        suf = [0] * (n - 1)
        pre[0] = lcp[0]
        for j in range(1, n - 1):
            pre[j] = max(pre[j - 1], lcp[j])
        suf[n - 2] = lcp[n - 2]
        for j in range(n - 3, -1, -1):
            suf[j] = max(suf[j + 1], lcp[j])

        ans = [0] * n
        for i in range(n):
            best = 0
            if i >= 2:
                best = max(best, pre[i - 2])
            if i + 1 <= n - 2:
                best = max(best, suf[i + 1])
            if 1 <= i <= n - 2:
                best = max(best, lcp_of(words[i - 1], words[i + 1]))
            ans[i] = best
        return ans
