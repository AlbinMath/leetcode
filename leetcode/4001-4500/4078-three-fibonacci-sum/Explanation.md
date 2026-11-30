# LeetCode 4078: Three Fibonacci Sum

**LeetCode Problem #4078 — Three Fibonacci Sum**
Solve LeetCode Three Fibonacci Sum using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Three Fibonacci Sum |
| LeetCode | #4078 |
| Difficulty | Easy |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n`.

The **Fibonacci sequence** starts with 0 and 1, and each subsequent number is the sum of the previous two numbers. Its first few terms are `0, 1, 1, 2, 3, 5, 8, 13, ...`.

Return `true` if `n` can be expressed as the sum of **three consecutive terms** in the Fibonacci sequence, and `false` otherwise.

## Constraints
- `1 <= n <= 10^9`

## Examples
### Example 1
- **Input:** `n = 16`
- **Output:** `true`
- **Explanation:** The three consecutive terms 3, 5, and 8 have a sum of `3 + 5 + 8 = 16`.

### Example 2
- **Input:** `n = 8`
- **Output:** `false`
- **Explanation:** Although `1 + 2 + 5 = 8`, these terms are not consecutive in the Fibonacci sequence. No three consecutive terms have a sum of 8.

### Example 3
- **Input:** `n = 2`
- **Output:** `true`
- **Explanation:** The first three terms have a sum of `0 + 1 + 1 = 2`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Three Fibonacci Sum**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 16`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The three consecutive terms 3, 5, and 8 have a sum of `3 + 5 + 8 = 16`.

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
var threeFibonacciSum = function(n) {
    let a = 0, b = 1, c = 1;
    while (a + b + c < n) {
        let next = b + c;
        a = b;
        b = c;
        c = next;
    }
    return a + b + c === n;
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
- [1414. Find the Minimum Number of Fibonacci Numbers Whose Sum Is K](../../1001-1500/1414-find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k/)
- [1013. Partition Array Into Three Parts With Equal Sum](../../1001-1500/1013-partition-array-into-three-parts-with-equal-sum/)
- [1262. Greatest Sum Divisible by Three](../../1001-1500/1262-greatest-sum-divisible-by-three/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/three-fibonacci-sum/)
