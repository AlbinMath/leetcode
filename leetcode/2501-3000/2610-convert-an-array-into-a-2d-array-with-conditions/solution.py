from typing import List
from collections import defaultdict

class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        seen = defaultdict(int)
        res = []
        for x in nums:
            r = seen[x]
            if r == len(res):
                res.append([])
            res[r].append(x)
            seen[x] += 1
        return res
