from typing import List

class Solution:
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        rows, cols = set(), set()
        res = 0
        for t, i, v in reversed(queries):
            if t == 0:
                if i not in rows:
                    res += v * (n - len(cols))
                    rows.add(i)
            else:
                if i not in cols:
                    res += v * (n - len(rows))
                    cols.add(i)
        return res
