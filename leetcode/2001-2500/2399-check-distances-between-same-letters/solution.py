from typing import List

class Solution:
    def checkDistances(self, s: str, distance: List[int]) -> bool:
        first = [-1] * 26
        for i, c in enumerate(s):
            x = ord(c) - 97
            if first[x] == -1:
                first[x] = i
            elif i - first[x] - 1 != distance[x]:
                return False
        return True
