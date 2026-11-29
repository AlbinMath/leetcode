# LeetCode 3609: Minimum Moves to Reach Target in Grid

**LeetCode Problem #3609 — Minimum Moves to Reach Target in Grid**
Solve LeetCode Minimum Moves to Reach Target in Grid using Python and Tree & Graph. This solution finds the optimal result using Depth-First Search (DFS) / Breadth-First Search (BFS) in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Moves to Reach Target in Grid |
| LeetCode | #3609 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Depth-First Search (DFS) / Breadth-First Search (BFS) |
| Data Structure | Tree / Graph / Grid |
| Pattern | Tree & Graph |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given four integers `sx`, `sy`, `tx`, and `ty`, representing two points `(sx, sy)` and `(tx, ty)` on an infinitely large 2D grid.

You start at `(sx, sy)`.

At any point `(x, y)`, define `m = max(x, y)`. You can either:

Move to `(x + m, y)`, or 
 Move to `(x, y + m)`.

Return the **minimum** number of moves required to reach `(tx, ty)`. If it is impossible to reach the target, return -1.

## Constraints
- `0 <= sx <= tx <= 10^9`
- `0 <= sy <= ty <= 10^9`

## Examples
### Example 1
- **Input:** `sx = 1, sy = 2, tx = 5, ty = 4`
- **Output:** `2`
- **Explanation:** The optimal path is: 

 
 Move 1: `max(1, 2) = 2`. Increase the y-coordinate by 2, moving from `(1, 2)` to `(1, 2 + 2) = (1, 4)`. 
 Move 2: `max(1, 4) = 4`. Increase the x-coordinate by 4, moving from `(1, 4)` to `(1 + 4, 4) = (5, 4)`. 
 

 Thus, the minimum number of moves to reach `(5, 4)` is 2.

### Example 2
- **Input:** `sx = 0, sy = 1, tx = 2, ty = 3`
- **Output:** `3`
- **Explanation:** The optimal path is: 

 
 Move 1: `max(0, 1) = 1`. Increase the x-coordinate by 1, moving from `(0, 1)` to `(0 + 1, 1) = (1, 1)`. 
 Move 2: `max(1, 1) = 1`. Increase the x-coordinate by 1, moving from `(1, 1)` to `(1 + 1, 1) = (2, 1)`. 
 Move 3: `max(2, 1) = 2`. Increase the y-coordinate by 2, moving from `(2, 1)` to `(2, 1 + 2) = (2, 3)`. 
 

 Thus, the minimum number of moves to reach `(2, 3)` is 3.

### Example 3
- **Input:** `sx = 1, sy = 1, tx = 2, ty = 2`
- **Output:** `-1`
- **Explanation:** It is impossible to reach `(2, 2)` from `(1, 1)` using the allowed moves. Thus, the answer is -1.

## Key Insight
Leverage **Tree & Graph** with **Tree / Graph / Grid** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Moves to Reach Target in Grid**, we observe the problem requirements and utilize the **Tree & Graph** technique. We perform a recursive Depth-First Search (DFS) traversal. The algorithm handles base cases at leaf nodes and aggregates results from subtrees back up to the root.

## Algorithm
1. Define base cases for null/leaf nodes.
2. Recursively traverse child nodes.
3. Combine child results to determine current node output.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `sx = 1, sy = 2, tx = 5, ty = 4`.
2. **Processing Steps:** We apply **Depth-First Search (DFS) / Breadth-First Search (BFS)** using our **Tree / Graph / Grid**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The optimal path is: 

 
 Move 1: `max(1, 2) = 2`. Increase the y-coordinate by 2, moving from `(1, 2)` to `(1, 2 + 2) = (1, 4)`. 
 Move 2: `max(1, 4) = 4`. Increase the x-coordinate by 4, moving from `(1, 4)` to `(1 + 4, 4) = (5, 4)`. 
 

 Thus, the minimum number of moves to reach `(5, 4)` is 2.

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
class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        def walk(a, b, steps):
            while True:
                if a < sx or b < sy:
                    return -1
                if a == sx and b == sy:
                    return steps
                if a == b:
                    if a == 0:
                        return -1
                    r1 = walk(0, a, steps + 1)
                    r2 = walk(a, 0, steps + 1)
                    cands = [r for r in (r1, r2) if r != -1]
                    return min(cands) if cands else -1
                if a > b:
                    if a >= 2 * b:
                        if a % 2:
                            return -1
                        a //= 2
                    else:
                        a -= b
                else:
                    if b >= 2 * a:
                        if b % 2:
                            return -1
                        b //= 2
                    else:
                        b -= a
                steps += 1

        return walk(tx, ty, 0)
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
- [1210. Minimum Moves to Reach Target with Rotations](../../1001-1500/1210-minimum-moves-to-reach-target-with-rotations/)
- [2139. Minimum Moves to Reach Target Score](../../2001-2500/2139-minimum-moves-to-reach-target-score/)
- [4034. Minimum Bishop Moves to Reach Target](../../4001-4500/4034-minimum-bishop-moves-to-reach-target/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-moves-to-reach-target-in-grid/)
