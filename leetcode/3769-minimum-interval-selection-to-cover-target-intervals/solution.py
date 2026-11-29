class Solution:
    def minSelection(
        self, availableIntervals: list[list[int]], targetIntervals: list[list[int]]
    ) -> int:
        targetIntervals.sort()
        merged = []
        for l, r in targetIntervals:
            if not merged or l > merged[-1][1]:
                merged.append([l, r])
            elif r > merged[-1][1]:
                merged[-1][1] = r

        availableIntervals.sort()
        n = len(availableIntervals)
        idx = 0
        max_reach = -1
        prev_covered = -1
        count = 0

        for l, r in merged:
            if count > 0 and prev_covered >= r:
                continue

            curr = prev_covered if (count > 0 and prev_covered >= l) else l

            if curr == r:
                while idx < n and availableIntervals[idx][0] <= r:
                    if availableIntervals[idx][1] > max_reach:
                        max_reach = availableIntervals[idx][1]
                    idx += 1
                if max_reach < r:
                    return -1
                count += 1
                prev_covered = max_reach
                continue

            while curr < r:
                while idx < n and availableIntervals[idx][0] <= curr:
                    if availableIntervals[idx][1] > max_reach:
                        max_reach = availableIntervals[idx][1]
                    idx += 1
                if max_reach <= curr:
                    return -1
                count += 1
                curr = max_reach
                prev_covered = max_reach

        return count
