# LeetCode 3201: Find the Maximum Length of Valid Subsequence I

**LeetCode Problem #3201 — Find the Maximum Length of Valid Subsequence I**
Solve LeetCode Find the Maximum Length of Valid Subsequence I using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Maximum Length of Valid Subsequence I |
| LeetCode | #3201 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`.
 A subsequence `sub` of `nums` with length `x` is called **valid** if it satisfies:

`(sub[0] + sub[1]) % 2 == (sub[1] + sub[2]) % 2 == ... == (sub[x - 2] + sub[x - 1]) % 2.`

Return the length of the **longest** **valid** subsequence of `nums`.

## Constraints
- `2 <= nums.length <= 2 * 10^5`
- `1 <= nums[i] <= 10^7`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4]`
- **Output:** `4`
- **Explanation:** The longest valid subsequence is `[1, 2, 3, 4]`.

### Example 2
- **Input:** `nums = [1,2,1,1,2,1,2]`
- **Output:** `6`
- **Explanation:** The longest valid subsequence is `[1, 2, 1, 2, 1, 2]`.

### Example 3
- **Input:** `nums = [1,3]`
- **Output:** `2`
- **Explanation:** The longest valid subsequence is `[1, 3]`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find the Maximum Length of Valid Subsequence I**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** The longest valid subsequence is `[1, 2, 3, 4]`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for DP Table / Array.

## Pattern
**Dynamic Programming**

## Topics
- Dynamic Programming
- Memoization
- State Transition

## Language
JavaScript

## Source Code
- [solution.js](./solution.js)


```javascript
var maximumLength = function(nums) {
    let evenCount = 0;
    let oddCount = 0;

    for (const num of nums) {
        if (num % 2 === 0) {
            evenCount++;
        } else {
            oddCount++;
        }
    }

    let alternating = 1;
    let previousParity = nums[0] % 2;

    for (let i = 1; i < nums.length; i++) {
        const currentParity = nums[i] % 2;

        if (currentParity !== previousParity) {
            alternating++;
            previousParity = currentParity;
        }
    }

    return Math.max(evenCount, oddCount, alternating);
};
```

## Why This Works
By utilizing **Dynamic Programming**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Incorrect base case initialization.
2. Flawed state transition equation.
3. Storing unnecessary state leading to Memory Limit Exceeded (MLE).

## Interview Notes
- **Tests:** Subproblem decomposition, state transition logic, and space optimization.
- **Follow-up:** Can space complexity be reduced from $O(n^2)$ to $O(n)$ or $O(1)$?

## Related Problems
- [3202. Find the Maximum Length of Valid Subsequence II](../../3001-3500/3202-find-the-maximum-length-of-valid-subsequence-ii/)
- [3176. Find the Maximum Length of a Good Subsequence I](../../3001-3500/3176-find-the-maximum-length-of-a-good-subsequence-i/)
- [3177. Find the Maximum Length of a Good Subsequence II](../../3001-3500/3177-find-the-maximum-length-of-a-good-subsequence-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-i/)
