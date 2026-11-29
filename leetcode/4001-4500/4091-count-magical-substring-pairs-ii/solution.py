class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        nums = [ord(ch) - 97 for ch in s]

        right_counts = [[0] * 27 for _ in range(n + 1)]
        
        active = []
        for start in range(n - 1, 0, -1):
            c = nums[start]
            for idx in range(len(active)):
                if active[idx][1] == c:
                    active.pop(idx)
                    break
            active.insert(0, (start, c))

            rc = right_counts[start]
            m = len(active)
            for d in range(1, m):
                rc[d] = active[d][0] - active[d - 1][0]
            rc[m] = n - active[m - 1][0]

        ans = 0
        left_active = []
        for j in range(n - 1):
            c = nums[j]
            for idx in range(len(left_active)):
                if left_active[idx][1] == c:
                    left_active.pop(idx)
                    break
            left_active.insert(0, (j, c))

            rc = right_counts[j + 1]
            m = len(left_active)
            for d in range(1, m):
                left_cnt = left_active[d - 1][0] - left_active[d][0]
                ans += left_cnt * rc[d]
            left_cnt = left_active[m - 1][0] + 1
            ans += left_cnt * rc[m]

        return ans
