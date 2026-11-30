# LeetCode 4127: Maximum Billboard Revenue

**LeetCode Problem #4127 — Maximum Billboard Revenue**
Solve LeetCode Maximum Billboard Revenue using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Billboard Revenue |
| LeetCode | #4127 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a ** strictly increasing ** integer array `positions`, where `positions[i]` is the location of city `i` on a straight line, and an integer array `revenue`, where `revenue[i]` is the revenue from a normal billboard at city `i`.

You are also given two integers `gap` and `boost`.

You may build **at most** one billboard per city. Any two billboards must be **at least** `gap` apart, where the distance between cities `i` and `j` is `abs(positions[i] - positions[j])`.

You may make **at most** one of the built billboards **digital**. A digital billboard at city `i` earns `boost * revenue[i]` instead of `revenue[i]`, but must be **at least** `2 * gap` from every other billboard.

Return the **maximum** total revenue.

## Constraints
- `1 <= positions.length == revenue.length <= 10^5`
- `1 <= positions[i], revenue[i] <= 10^5`
- `1 <= gap, boost <= 10^5`
- `positions` is sorted in strictly increasing order

## Examples
### Example 1
- **Input:** `positions = [1,5,9], revenue = [2,3,4], gap = 4, boost = 2`
- **Output:** `10`
- **Explanation:** Build a digital billboard at `positions[2] = 9`, earning `boost * revenue[2] = 2 * 4 = 8`. 
 Every other billboard must be at least `2 * gap = 8` away from it:
 
 `positions[2] - positions[1] = 9 - 5 = 4`, which is less than 8, so this city is not used. 
 `positions[2] - positions[0] = 9 - 1 = 8`, which is allowed. 
 
 
 Build a normal billboard at `positions[0] = 1`, earning `revenue[0] = 2`. 
 Total is `8 + 2 = 10`.

### Example 2
- **Input:** `positions = [1,3,5], revenue = [2,6,3], gap = 2, boost = 2`
- **Output:** `12`
- **Explanation:** Build a digital billboard at `positions[1] = 3`, earning `boost * revenue[1] = 2 * 6 = 12`. 
 Every other billboard must be at least `2 * gap = 4` away from it:
 
 `positions[1] - positions[0] = 3 - 1 = 2`, which is less than 4, so this city is not used. 
 `positions[2] - positions[1] = 5 - 3 = 2`, which is less than 4, so this city is not used. 
 
 
 Total is 12, from this single billboard.

### Example 3
- **Input:** `positions = [1,3,5], revenue = [2,3,2], gap = 2, boost = 2`
- **Output:** `7`
- **Explanation:** Build normal billboards at all three cities, which is allowed since no digital billboard is required:
 
 `positions[1] - positions[0] = 3 - 1 = 2`, which is at least `gap = 2`. 
 `positions[2] - positions[1] = 5 - 3 = 2`, which is at least `gap = 2`. 
 
 
 Total is `2 + 3 + 2 = 7`.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Billboard Revenue**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `positions = [1,5,9], revenue = [2,3,4], gap = 4, boost = 2`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `10`.
4. **Verification:** Build a digital billboard at `positions[2] = 9`, earning `boost * revenue[2] = 2 * 4 = 8`. 
 Every other billboard must be at least `2 * gap = 8` away from it:
 
 `positions[2] - positions[1] = 9 - 5 = 4`, which is less than 8, so this city is not used. 
 `positions[2] - positions[0] = 9 - 1 = 8`, which is allowed. 
 
 
 Build a normal billboard at `positions[0] = 1`, earning `revenue[0] = 2`. 
 Total is `8 + 2 = 10`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Tree / Graph / Grid.

## Pattern
**Tree & Graph**

## Topics
- Tree
- Graph
- DFS
- BFS

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from bisect import bisect_left, bisect_right

class Solution:
    def maxRevenue(self, positions, revenue, gap, boost):
        n = len(positions)
        P = [0] * (n + 1)
        for i in range(n):
            j = bisect_right(positions, positions[i] - gap)
            P[i + 1] = max(P[i], revenue[i] + P[j])

        S = [0] * (n + 2)
        for i in range(n - 1, -1, -1):
            j = bisect_left(positions, positions[i] + gap)
            S[i] = max(S[i + 1], revenue[i] + S[j])

        ans = P[n]
        for d in range(n):
            l = bisect_right(positions, positions[d] - 2 * gap)
            r = bisect_left(positions, positions[d] + 2 * gap)
            ans = max(ans, boost * revenue[d] + P[l] + S[r])
        return ans
```

## Why This Works
By utilizing **Tree & Graph**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [53. Maximum Subarray](../../0001-0500/0053-maximum-subarray/)
- [104. Maximum Depth of Binary Tree](../../0001-0500/0104-maximum-depth-of-binary-tree/)
- [124. Binary Tree Maximum Path Sum](../../0001-0500/0124-binary-tree-maximum-path-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-billboard-revenue/)
