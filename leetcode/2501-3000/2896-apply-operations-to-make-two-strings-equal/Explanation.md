# LeetCode 2896: Apply Operations to Make Two Strings Equal

**LeetCode Problem #2896 — Apply Operations to Make Two Strings Equal**
Solve LeetCode Apply Operations to Make Two Strings Equal using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Apply Operations to Make Two Strings Equal |
| LeetCode | #2896 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two **0-indexed** binary strings `s1` and `s2`, both of length `n`, and a positive integer `x`.

You can perform any of the following operations on the string `s1` **any** number of times:

Choose two indices `i` and `j`, and flip both `s1[i]` and `s1[j]`. The cost of this operation is `x`. 
 Choose an index `i` such that `i < n - 1` and flip both `s1[i]` and `s1[i + 1]`. The cost of this operation is `1`.

Return *the **minimum** cost needed to make the strings *`s1`* and *`s2`* equal, or return *`-1`* if it is impossible.*

**Note** that flipping a character means changing it from `0` to `1` or vice-versa.

## Constraints
- `n == s1.length == s2.length`
- `1 <= n, x <= 500`
- `s1` and `s2` consist only of the characters `'0'` and `'1'`.

## Examples
### Example 1
- **Input:** `s1 = "1100011000", s2 = "0101001010", x = 2`
- **Output:** `4`
- **Explanation:** We can do the following operations:
- Choose i = 3 and apply the second operation. The resulting string is s1 = "110

### Example 2
- **Input:** `s1 = "10110", s2 = "00011", x = 4`
- **Output:** `-1`
- **Explanation:** It is not possible to make the two strings equal.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Apply Operations to Make Two Strings Equal**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s1 = "1100011000", s2 = "0101001010", x = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** We can do the following operations:
- Choose i = 3 and apply the second operation. The resulting string is s1 = "110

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
var minOperations = function(s1, s2, x) {
    const n = s1.length;

    const pos = [];

    for (let i = 0; i < n; i++) {
        if (s1[i] !== s2[i]) {
            pos.push(i);
        }
    }

    const m = pos.length;

    if (m % 2 !== 0) {
        return -1;
    }
    if (m === 0) {
        return 0;
    }

    const dp = new Array(m + 1).fill(0);

    dp[1] = x;

    for (let i = 2; i <= m; i++) {
        const cost1 = dp[i - 1] + x;

        const distance = pos[i - 1] - pos[i - 2];
        const cost2 = dp[i - 2] + 2 * distance;

        dp[i] = Math.min(cost1, cost2);
    }

    return dp[m] / 2;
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
- [2546. Apply Bitwise Operations to Make Strings Equal](../../2501-3000/2546-apply-bitwise-operations-to-make-strings-equal/)
- [2772. Apply Operations to Make All Array Elements Equal to Zero](../../2501-3000/2772-apply-operations-to-make-all-array-elements-equal-to-zero/)
- [3091. Apply Operations to Make Sum of Array Greater Than or Equal to k](../../3001-3500/3091-apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/apply-operations-to-make-two-strings-equal/)
