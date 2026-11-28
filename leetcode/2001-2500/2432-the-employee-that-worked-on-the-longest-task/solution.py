from typing import List

class Solution:
    def hardestWorker(self, n: int, logs: List[List[int]]) -> int:
        prev = 0
        best_time = 0
        best_id = n
        for emp, leave in logs:
            d = leave - prev
            if d > best_time or (d == best_time and emp < best_id):
                best_time = d
                best_id = emp
            prev = leave
        return best_id
