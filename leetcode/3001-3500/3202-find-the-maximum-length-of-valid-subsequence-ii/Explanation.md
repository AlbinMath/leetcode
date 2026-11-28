# LeetCode 3202: Find the Maximum Length of Valid Subsequence II

**LeetCode Problem #3202 — Find the Maximum Length of Valid Subsequence II**
Solve LeetCode Find the Maximum Length of Valid Subsequence II using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Maximum Length of Valid Subsequence II |
| LeetCode | #3202 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` and a **positive** integer `k`.
 A subsequence `sub` of `nums` with length `x` is called **valid** if it satisfies:

`(sub[0] + sub[1]) % k == (sub[1] + sub[2]) % k == ... == (sub[x - 2] + sub[x - 1]) % k.` 
 
Return the length of the **longest** **valid** subsequence of `nums`.

## Constraints
- `2 <= nums.length <= 10^3`
- `1 <= nums[i] <= 10^7`
- `1 <= k <= 10^3`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4,5], k = 2`
- **Output:** `5`
- **Explanation:** The longest valid subsequence is `[1, 2, 3, 4, 5]`.

### Example 2
- **Input:** `nums = [1,4,2,3,1,4], k = 3`
- **Output:** `4`
- **Explanation:** The longest valid subsequence is `[1, 4, 1, 4]`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find the Maximum Length of Valid Subsequence II**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4,5], k = 2`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** The longest valid subsequence is `[1, 2, 3, 4, 5]`.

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
var maximumLength = function(nums, k) {
    const dp = Array.from(
        { length: k },
        () => new Array(k).fill(0)
    );

    let answer = 0;

    for (const num of nums) {
        const remainder = num % k;

        for (let prev = 0; prev < k; prev++) {
            dp[prev][remainder] = dp[remainder][prev] + 1;

            answer = Math.max(
                answer,
                dp[prev][remainder]
            );
        }
    }

    return answer;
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
- [3201. Find the Maximum Length of Valid Subsequence I](../../3001-3500/3201-find-the-maximum-length-of-valid-subsequence-i/)
- [3176. Find the Maximum Length of a Good Subsequence I](../../3001-3500/3176-find-the-maximum-length-of-a-good-subsequence-i/)
- [3177. Find the Maximum Length of a Good Subsequence II](../../3001-3500/3177-find-the-maximum-length-of-a-good-subsequence-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/)
