# LeetCode 3274: Check if Two Chessboard Squares Have the Same Color

**LeetCode Problem #3274 — Check if Two Chessboard Squares Have the Same Color**
Solve LeetCode Check if Two Chessboard Squares Have the Same Color using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Check if Two Chessboard Squares Have the Same Color |
| LeetCode | #3274 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings, `coordinate1` and `coordinate2`, representing the coordinates of a square on an `8 x 8` chessboard.

Below is the chessboard for reference.

Return `true` if these two squares have the same color and `false` otherwise.

The coordinate will always represent a valid chessboard square. The coordinate will always have the letter first (indicating its column), and the number second (indicating its row).

## Constraints
- `coordinate1.length == coordinate2.length == 2`
- `'a' <= coordinate1[0], coordinate2[0] <= 'h'`
- `'1' <= coordinate1[1], coordinate2[1] <= '8'`

## Examples
### Example 1
- **Input:** `coordinate1 = "a1", coordinate2 = "c3"`
- **Output:** `true`
- **Explanation:** Both squares are black.

### Example 2
- **Input:** `coordinate1 = "a1", coordinate2 = "h3"`
- **Output:** `false`
- **Explanation:** Square `"a1"` is black and `"h3"` is white.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Check if Two Chessboard Squares Have the Same Color**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `coordinate1 = "a1", coordinate2 = "c3"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Both squares are black.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var checkTwoChessboards = function(coordinate1, coordinate2) {
    const color1 =
        (coordinate1.charCodeAt(0) - 96 + Number(coordinate1[1])) % 2;

    const color2 =
        (coordinate2.charCodeAt(0) - 96 + Number(coordinate2[1])) % 2;

    return color1 === color2;
};
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1941. Check if All Characters Have Equal Number of Occurrences](../../1501-2000/1941-check-if-all-characters-have-equal-number-of-occurrences/)
- [2446. Determine if Two Events Have Conflict](../../2001-2500/2446-determine-if-two-events-have-conflict/)
- [2038. Remove Colored Pieces if Both Neighbors are the Same Color](../../2001-2500/2038-remove-colored-pieces-if-both-neighbors-are-the-same-color/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/check-if-two-chessboard-squares-have-the-same-color/)
