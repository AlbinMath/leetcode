# LeetCode 4034: Minimum Bishop Moves to Reach Target

**LeetCode Problem #4034 — Minimum Bishop Moves to Reach Target**
Solve LeetCode Minimum Bishop Moves to Reach Target using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Bishop Moves to Reach Target |
| LeetCode | #4034 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
There is an `8 x 8` empty chessboard with **1-indexed** rows and columns.

You are given an array `source = [sr, sc]` representing the starting position of a **bishop**, and an array `target = [tr, tc]` representing the target position.

In one move, the bishop travels one or more squares along a single **diagonal** direction, staying within the board.

Return the **minimum** number of moves for the bishop to land **exactly** on `target`. If it can never reach `target`, return -1.

## Constraints
- `source.length == target.length == 2`
- `1 <= sr, sc, tr, tc <= 8`
- `source != target`

## Examples
### Example 1
- **Input:** `source = [8,1], target = [1,8]`
- **Output:** `1`

### Example 2
- **Input:** `source = [4,2], target = [1,3]`
- **Output:** `2`
- **Explanation:** The bishop moves from `(4, 2)` to `(3, 1)`, then from `(3, 1)` to `(1, 3)`, reaching the target in 2 moves.

### Example 3
- **Input:** `source = [1,1], target = [3,4]`
- **Output:** `-1`
- **Explanation:** No matter how many diagonal moves it makes, the bishop starting at `(1, 1)` can never land on `(3, 4)`. Thus, the answer is -1.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Bishop Moves to Reach Target**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `source = [8,1], target = [1,8]`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.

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
var minBishopMoves = function(source, target) {
    const [sr, sc] = source;
    const [tr, tc] = target;

    const rowDiff = Math.abs(sr - tr);
    const colDiff = Math.abs(sc - tc);

    if (rowDiff === colDiff) {
        return 1;
    }

    if ((sr + sc) % 2 !== (tr + tc) % 2) {
        return -1;
    }

    return 2;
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
- [1210. Minimum Moves to Reach Target with Rotations](../../1001-1500/1210-minimum-moves-to-reach-target-with-rotations/)
- [2139. Minimum Moves to Reach Target Score](../../2001-2500/2139-minimum-moves-to-reach-target-score/)
- [3609. Minimum Moves to Reach Target in Grid](../../3501-4000/3609-minimum-moves-to-reach-target-in-grid/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-bishop-moves-to-reach-target/)
