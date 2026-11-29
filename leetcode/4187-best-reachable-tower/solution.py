class Solution:
    def bestTower(self, towers, center, radius):
        cx, cy = center
        best = None  # (q, x, y)
        for x, y, q in towers:
            if abs(x - cx) + abs(y - cy) <= radius:
                if best is None or q > best[0] or (q == best[0] and (x, y) < (best[1], best[2])):
                    best = (q, x, y)
        return [-1, -1] if best is None else [best[1], best[2]]
