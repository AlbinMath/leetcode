

class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        prev = 0
        best_time = 0
        best_idx = 0
        for idx, t in events:
            d = t - prev
            if d > best_time or (d == best_time and idx < best_idx):
                best_time = d
                best_idx = idx
            prev = t
        return best_idx
