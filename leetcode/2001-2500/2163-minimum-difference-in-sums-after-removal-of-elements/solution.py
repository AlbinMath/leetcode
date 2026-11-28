import heapq
from typing import List

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        n = len(nums) // 3

        left = [0] * (2 * n + 1)
        max_heap = []  
        s = 0
        for i in range(2 * n):
            heapq.heappush(max_heap, -nums[i])
            s += nums[i]
            if len(max_heap) > n:
                s += heapq.heappop(max_heap)  
            if i + 1 >= n:
                left[i + 1] = s

        right = [0] * (2 * n + 1)
        min_heap = []
        s = 0
        for i in range(3 * n - 1, n - 1, -1):
            heapq.heappush(min_heap, nums[i])
            s += nums[i]
            if len(min_heap) > n:
                s -= heapq.heappop(min_heap)
            if i <= 2 * n:
                right[i] = s

        return min(left[k] - right[k] for k in range(n, 2 * n + 1))
