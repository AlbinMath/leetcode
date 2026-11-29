class Solution:
    def minimumIndex(self, capacity, itemSize):
        best = -1
        for i, c in enumerate(capacity):
            if c >= itemSize and (best == -1 or c < capacity[best]):
                best = i
        return best
