# LeetCode 2849: Determine if a Cell Is Reachable at a Given Time

**LeetCode Problem #2849 — Determine if a Cell Is Reachable at a Given Time**
Solve LeetCode Determine if a Cell Is Reachable at a Given Time using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Determine if a Cell Is Reachable at a Given Time |
| LeetCode | #2849 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given four integers `sx`, `sy`, `fx`, `fy`, and a **non-negative** integer `t`.

In an infinite 2D grid, you start at the cell `(sx, sy)`. Each second, you **must** move to any of its adjacent cells.

Return `true` *if you can reach cell *`(fx, fy)` *after** exactly*** `t` ***seconds***, *or* `false` *otherwise*.

A cell's **adjacent cells** are the 8 cells around it that share at least one corner with it. You can visit the same cell several times.

## Constraints
- `1 <= sx, sy, fx, fy <= 10^9`
- `0 <= t <= 10^9`

## Examples
### Example 1
- **Input:** `sx = 2, sy = 4, fx = 7, fy = 7, t = 6`
- **Output:** `true`
- **Explanation:** Starting at cell (2, 4), we can reach cell (7, 7) in exactly 6 seconds by going through the cells depicted in the picture above.

### Example 2
- **Input:** `sx = 3, sy = 1, fx = 7, fy = 3, t = 3`
- **Output:** `false`
- **Explanation:** Starting at cell (3, 1), it takes at least 4 seconds to reach cell (7, 3) by going through the cells depicted in the picture above. Hence, we cannot reach cell (7, 3) at the third second.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Determine if a Cell Is Reachable at a Given Time**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `sx = 2, sy = 4, fx = 7, fy = 7, t = 6`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Starting at cell (2, 4), we can reach cell (7, 7) in exactly 6 seconds by going through the cells depicted in the picture above.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var isReachableAtTime = function(sx, sy, fx, fy, t) {
    let dx = Math.abs(fx - sx);
    let dy = Math.abs(fy - sy);

    let minTime = Math.max(dx, dy);

    if (dx === 0 && dy === 0 && t === 1) {
        return false;
    }

    return minTime <= t;
};
```

## Why This Works
By utilizing **Math & Logic**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [949. Largest Time for Given Digits](../../0501-1000/0949-largest-time-for-given-digits/)
- [1450. Number of Students Doing Homework at a Given Time](../../1001-1500/1450-number-of-students-doing-homework-at-a-given-time/)
- [2577. Minimum Time to Visit a Cell In a Grid](../../2501-3000/2577-minimum-time-to-visit-a-cell-in-a-grid/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/determine-if-a-cell-is-reachable-at-a-given-time/)
