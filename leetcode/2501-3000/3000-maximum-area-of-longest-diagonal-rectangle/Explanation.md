# LeetCode 3000: Maximum Area of Longest Diagonal Rectangle

**LeetCode Problem #3000 — Maximum Area of Longest Diagonal Rectangle**
Solve LeetCode Maximum Area of Longest Diagonal Rectangle using JavaScript and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Area of Longest Diagonal Rectangle |
| LeetCode | #3000 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a 2D **0-indexed **integer array `dimensions`.

For all indices `i`, `0 <= i < dimensions.length`, `dimensions[i][0]` represents the length and `dimensions[i][1]` represents the width of the rectangle `i` .

Return *the **area** of the rectangle having the **longest** diagonal. If there are multiple rectangles with the longest diagonal, return the area of the rectangle having the **maximum** area.*

## Constraints
- `1 <= dimensions.length <= 100`
- ` dimensions[i].length == 2 `
- ` 1 <= dimensions[i][0], dimensions[i][1] <= 100 `

## Examples
### Example 1
- **Input:** `dimensions = [[9,3],[8,6]]`
- **Output:** `48`
- **Explanation:** For index = 0, length = 9 and width = 3. Diagonal length = sqrt(9 * 9 + 3 * 3) = sqrt(90) &asymp; 9.487.
For index = 1, length = 8 and width = 6. Diagonal length = sqrt(8 * 8 + 6 * 6) = sqrt(100) = 10.
So, the rectangle at index 1 has a greater diagonal length therefore we return area = 8 * 6 = 48.

### Example 2
- **Input:** `dimensions = [[3,4],[4,3]]`
- **Output:** `12`
- **Explanation:** Length of diagonal is the same for both which is 5, so maximum area = 12.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximum Area of Longest Diagonal Rectangle**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `dimensions = [[9,3],[8,6]]`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `48`.
4. **Verification:** For index = 0, length = 9 and width = 3. Diagonal length = sqrt(9 * 9 + 3 * 3) = sqrt(90) &asymp; 9.487.
For index = 1, length = 8 and width = 6. Diagonal length = sqrt(8 * 8 + 6 * 6) = sqrt(100) = 10.
So, the rectangle at index 1 has a greater diagonal length therefore we return area = 8 * 6 = 48.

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
var areaOfMaxDiagonal = function(dimensions) {
    let maxDiagonal = 0;
    let maxArea = 0;

    for (const [length, width] of dimensions) {
        const diagonal = length * length + width * width;
        const area = length * width;

        if (
            diagonal > maxDiagonal ||
            (diagonal === maxDiagonal && area > maxArea)
        ) {
            maxDiagonal = diagonal;
            maxArea = area;
        }
    }

    return maxArea;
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
- [3380. Maximum Area Rectangle With Point Constraints I](../../3001-3500/3380-maximum-area-rectangle-with-point-constraints-i/)
- [3382. Maximum Area Rectangle With Point Constraints II](../../3001-3500/3382-maximum-area-rectangle-with-point-constraints-ii/)
- [1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts](../../1001-1500/1465-maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-area-of-longest-diagonal-rectangle/)
