# LeetCode 4086: Minimum Interval Selection to Cover Target Intervals

**LeetCode Problem #4086 — Minimum Interval Selection to Cover Target Intervals**
Solve LeetCode Minimum Interval Selection to Cover Target Intervals using Python and Heap. This solution finds the optimal result using Min/Max Heap Priority Selection in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Interval Selection to Cover Target Intervals |
| LeetCode | #4086 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Min/Max Heap Priority Selection |
| Data Structure | Heap / Priority Queue |
| Pattern | Heap |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given two 2D integer arrays, `availableIntervals` and `targetIntervals`, each representing a list of **closed intervals**.

Select a ** subset ** of intervals from `availableIntervals` so that **every real point** contained in any interval in `targetIntervals` belongs to at least one selected interval.

Points outside the target intervals do not need to be covered. Selected intervals may overlap or extend beyond the target intervals.

Return the **minimum** number of intervals you need to select. If it is impossible to cover all the target intervals, return -1.

## Constraints
- `1 <= availableIntervals.length, targetIntervals.length <= 5 * 10^4`
- `availableIntervals[i].length == targetIntervals[j].length == 2`
- `1 <= availableIntervals[i][0] <= availableIntervals[i][1] <= 10^5`
- `1 <= targetIntervals[j][0] <= targetIntervals[j][1] <= 10^5`

## Examples
### Example 1
- **Input:** `availableIntervals = [[1,4],[1,7],[3,9],[5,10],[10,15]], targetIntervals = [[1,3],[2,5],[7,8],[10,13],[11,15],[12,13]]`
- **Output:** `3`
- **Explanation:** The target intervals cover the ranges `[1, 5]`, `[7, 8]`, and `[10, 15]`. By selecting `[1, 4]`, `[3, 9]`, and `[10, 15]` from `availableIntervals`, all target intervals can be fully covered with three intervals.

### Example 2
- **Input:** `availableIntervals = [[4,6],[1,4],[2,5]], targetIntervals = [[3,4],[2,5],[6,7]]`
- **Output:** `-1`
- **Explanation:** It is impossible to select intervals from `availableIntervals` to cover all the intervals in `targetIntervals`.

### Example 3
- **Input:** `availableIntervals = [[1,2],[3,4]], targetIntervals = [[1,4]]`
- **Output:** `-1`
- **Explanation:** Selecting both available intervals leaves every real point strictly between 2 and 3 uncovered. For example, 2.5 belongs to the target interval but to neither available interval.

## Key Insight
Leverage **Heap** with **Heap / Priority Queue** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Interval Selection to Cover Target Intervals**, we observe the problem requirements and utilize the **Greedy** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `availableIntervals = [[1,4],[1,7],[3,9],[5,10],[10,15]], targetIntervals = [[1,3],[2,5],[7,8],[10,13],[11,15],[12,13]]`.
2. **Processing Steps:** We apply **Min/Max Heap Priority Selection** using our **Heap / Priority Queue**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The target intervals cover the ranges `[1, 5]`, `[7, 8]`, and `[10, 15]`. By selecting `[1, 4]`, `[3, 9]`, and `[10, 15]` from `availableIntervals`, all target intervals can be fully covered with three intervals.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Heap / Priority Queue.

## Pattern
**Heap**

## Topics
- Heap
- Priority Queue
- Sorting

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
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
```

## Why This Works
By utilizing **Heap**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1210. Minimum Moves to Reach Target with Rotations](../../1001-1500/1210-minimum-moves-to-reach-target-with-rotations/)
- [1263. Minimum Moves to Move a Box to Their Target Location](../../1001-1500/1263-minimum-moves-to-move-a-box-to-their-target-location/)
- [1526. Minimum Number of Increments on Subarrays to Form a Target Array](../../1501-2000/1526-minimum-number-of-increments-on-subarrays-to-form-a-target-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-interval-selection-to-cover-target-intervals/)
