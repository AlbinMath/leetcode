# LeetCode 2834: Find the Minimum Possible Sum of a Beautiful Array

**LeetCode Problem #2834 — Find the Minimum Possible Sum of a Beautiful Array**
Solve LeetCode Find the Minimum Possible Sum of a Beautiful Array using JavaScript and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Minimum Possible Sum of a Beautiful Array |
| LeetCode | #2834 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given positive integers `n` and `target`.

An array `nums` is **beautiful** if it meets the following conditions:

`nums.length == n`. 
 `nums` consists of pairwise **distinct** **positive** integers. 
 There doesn't exist two **distinct** indices, `i` and `j`, in the range `[0, n - 1]`, such that `nums[i] + nums[j] == target`.

Return *the **minimum** possible sum that a beautiful array could have modulo *`10^9 + 7`.

## Constraints
- `1 <= n <= 10^9`
- `1 <= target <= 10^9`

## Examples
### Example 1
- **Input:** `n = 2, target = 3`
- **Output:** `4`
- **Explanation:** We can see that nums = [1,3] is beautiful.
- The array nums has length n = 2.
- The array nums consists of pairwise distinct positive integers.
- There doesn't exist two distinct indices, i and j, with nums[i] + nums[j] == 3.
It can be proven that 4 is the minimum possible sum that a beautiful array could have.

### Example 2
- **Input:** `n = 3, target = 3`
- **Output:** `8`
- **Explanation:** We can see that nums = [1,3,4] is beautiful.
- The array nums has length n = 3.
- The array nums consists of pairwise distinct positive integers.
- There doesn't exist two distinct indices, i and j, with nums[i] + nums[j] == 3.
It can be proven that 8 is the minimum possible sum that a beautiful array could have.

### Example 3
- **Input:** `n = 1, target = 1`
- **Output:** `1`
- **Explanation:** We can see, that nums = [1] is beautiful.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Minimum Possible Sum of a Beautiful Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 2, target = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** We can see that nums = [1,3] is beautiful.
- The array nums has length n = 2.
- The array nums consists of pairwise distinct positive integers.
- There doesn't exist two distinct indices, i and j, with nums[i] + nums[j] == 3.
It can be proven that 4 is the minimum possible sum that a beautiful array could have.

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
var minimumPossibleSum = function(n, target) {
    const MOD = 1000000007n;

    let N = BigInt(n);
    let T = BigInt(target);

    let m = N < T / 2n ? N : T / 2n;

    let sum1 = (m * (m + 1n)) / 2n;

    let remaining = N - m;

    let sum2 = remaining * (2n * T + remaining - 1n) / 2n;

    return Number((sum1 + sum2) % MOD);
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
- [2216. Minimum Deletions to Make Array Beautiful](../../2001-2500/2216-minimum-deletions-to-make-array-beautiful/)
- [2919. Minimum Increment Operations to Make Array Beautiful](../../2501-3000/2919-minimum-increment-operations-to-make-array-beautiful/)
- [3006. Find Beautiful Indices in the Given Array I](../../3001-3500/3006-find-beautiful-indices-in-the-given-array-i/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-minimum-possible-sum-of-a-beautiful-array/)
