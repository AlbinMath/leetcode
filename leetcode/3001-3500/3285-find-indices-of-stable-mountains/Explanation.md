# LeetCode 3285: Find Indices of Stable Mountains

**LeetCode Problem #3285 — Find Indices of Stable Mountains**
Solve LeetCode Find Indices of Stable Mountains using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Indices of Stable Mountains |
| LeetCode | #3285 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
There are `n` mountains in a row, and each mountain has a height. You are given an integer array `height` where `height[i]` represents the height of mountain `i`, and an integer `threshold`.

A mountain is called **stable** if the mountain just before it (**if it exists**) has a height **strictly greater** than `threshold`. **Note** that mountain 0 is **not** stable.

Return an array containing the indices of *all* **stable** mountains in **any** order.

## Constraints
- `2 <= n == height.length <= 100`
- `1 <= height[i] <= 100`
- `1 <= threshold <= 100`

## Examples
### Example 1
- **Input:** `height = [1,2,3,4,5], threshold = 2`
- **Output:** `[3,4]`
- **Explanation:** Mountain 3 is stable because `height[2] == 3` is greater than `threshold == 2`. 
 Mountain 4 is stable because `height[3] == 4` is greater than `threshold == 2`.

### Example 2
- **Input:** `height = [10,1,10,1,10], threshold = 3`
- **Output:** `[1,3]`

### Example 3
- **Input:** `height = [10,1,10,1,10], threshold = 10`
- **Output:** `[]`

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Indices of Stable Mountains**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `height = [1,2,3,4,5], threshold = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[3,4]`.
4. **Verification:** Mountain 3 is stable because `height[2] == 3` is greater than `threshold == 2`. 
 Mountain 4 is stable because `height[3] == 4` is greater than `threshold == 2`.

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
var stableMountains = function(height, threshold) {
    const result = [];

    for (let i = 1; i < height.length; i++) {
        if (height[i - 1] > threshold) {
            result.push(i);
        }
    }

    return result;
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
- [2089. Find Target Indices After Sorting Array](../../2001-2500/2089-find-target-indices-after-sorting-array/)
- [2200. Find All K-Distant Indices in an Array](../../2001-2500/2200-find-all-k-distant-indices-in-an-array/)
- [2420. Find All Good Indices](../../2001-2500/2420-find-all-good-indices/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-indices-of-stable-mountains/)
