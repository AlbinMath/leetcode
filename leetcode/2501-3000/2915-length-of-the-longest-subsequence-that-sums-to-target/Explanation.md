# LeetCode 2915: Length of the Longest Subsequence That Sums to Target

**LeetCode Problem #2915 — Length of the Longest Subsequence That Sums to Target**
Solve LeetCode Length of the Longest Subsequence That Sums to Target using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Length of the Longest Subsequence That Sums to Target |
| LeetCode | #2915 |
| Difficulty | Medium |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a **0-indexed** array of integers `nums`, and an integer `target`.

Return *the **length of the longest subsequence** of* `nums` *that sums up to* `target`. *If no such subsequence exists, return* `-1`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

## Constraints
- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`
- `1 <= target <= 1000`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4,5], target = 9`
- **Output:** `3`
- **Explanation:** There are 3 subsequences with a sum equal to 9: [4,5], [1,3,5], and [2,3,4]. The longest subsequences are [1,3,5], and [2,3,4]. Hence, the answer is 3.

### Example 2
- **Input:** `nums = [4,1,3,2,1,5], target = 7`
- **Output:** `4`
- **Explanation:** There are 5 subsequences with a sum equal to 7: [4,3], [4,1,2], [4,2,1], [1,1,5], and [1,3,2,1]. The longest subsequence is [1,3,2,1]. Hence, the answer is 4.

### Example 3
- **Input:** `nums = [1,1,5,4,5], target = 3`
- **Output:** `-1`
- **Explanation:** It can be shown that nums has no subsequence that sums up to 3.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Length of the Longest Subsequence That Sums to Target**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4,5], target = 9`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** There are 3 subsequences with a sum equal to 9: [4,5], [1,3,5], and [2,3,4]. The longest subsequences are [1,3,5], and [2,3,4]. Hence, the answer is 3.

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
var lengthOfLongestSubsequence = function(nums, target) {
    const dp = new Array(target + 1).fill(-Infinity);

    dp[0] = 0;

    for (const num of nums) {

        for (let sum = target; sum >= num; sum--) {

            if (dp[sum - num] !== -Infinity) {
                dp[sum] = Math.max(
                    dp[sum],
                    dp[sum - num] + 1
                );
            }
        }
    }

    return dp[target] === -Infinity ? -1 : dp[target];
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
- [873. Length of Longest Fibonacci Subsequence](../../0501-1000/0873-length-of-longest-fibonacci-subsequence/)
- [3752. Lexicographically Smallest Negated Permutation that Sums to Target](../../3501-4000/3752-lexicographically-smallest-negated-permutation-that-sums-to-target/)
- [2030. Smallest K-Length Subsequence With Occurrences of a Letter](../../2001-2500/2030-smallest-k-length-subsequence-with-occurrences-of-a-letter/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/length-of-the-longest-subsequence-that-sums-to-target/)
