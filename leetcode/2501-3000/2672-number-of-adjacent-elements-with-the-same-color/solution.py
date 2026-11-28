from typing import List

class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * n
        count = 0
        res = []
        for i, c in queries:
            old = colors[i]
            if old != 0:
                if i > 0 and colors[i - 1] == old:
                    count -= 1
                if i < n - 1 and colors[i + 1] == old:
                    count -= 1
            colors[i] = c
            if i > 0 and colors[i - 1] == c:
                count += 1
            if i < n - 1 and colors[i + 1] == c:
                count += 1
            res.append(count)
        return res
        
