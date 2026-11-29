class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        ans = 1

        def grow(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        for c in range(2 * n - 1):
            a, b = c // 2, c // 2 + (c & 1)
            a, b = grow(a, b)
            if a > b:          
                a, b = c // 2 + 1, c // 2   
            ans = max(ans, b - a + 1)
            if a > 0 or b < n - 1:
                ans = max(ans, b - a + 2)
            l, r = a - 1, b + 1
            if l >= 0 and r < n:
                x, y = grow(l - 1, r)
                ans = max(ans, y - x + 1)
                x, y = grow(l, r + 1)
                ans = max(ans, y - x + 1)
        return ans
