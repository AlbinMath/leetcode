

class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: List[int]) -> int:
        value = {chr(97 + i): i + 1 for i in range(26)}
        for c, v in zip(chars, vals):
            value[c] = v

        cur = best = 0
        for ch in s:
            cur = max(0, cur + value[ch])
            best = max(best, cur)
        return best
