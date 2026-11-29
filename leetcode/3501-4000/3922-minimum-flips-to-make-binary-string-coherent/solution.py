class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        ones = s.count('1')
        best = max(0, ones - 1)          
        best = min(best, n - ones)      
        if n >= 2:
            mid_ones = ones - (s[0] == '1') - (s[-1] == '1')
            cost = (s[0] != '1') + (s[-1] != '1') + mid_ones
            best = min(best, cost)       
        return best
