

class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        n = len(words)
        best = n
        for i, w in enumerate(words):
            if w == target:
                d = abs(i - startIndex)
                best = min(best, d, n - d)
        return best if best < n else -1
