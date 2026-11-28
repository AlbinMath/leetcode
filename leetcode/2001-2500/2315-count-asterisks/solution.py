class Solution:
    def countAsterisks(self, s: str) -> int:
        inside = False
        res = 0
        for ch in s:
            if ch == '|':
                inside = not inside
            elif ch == '*' and not inside:
                res += 1
        return res
