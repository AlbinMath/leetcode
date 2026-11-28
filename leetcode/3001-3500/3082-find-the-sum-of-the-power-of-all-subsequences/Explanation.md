# LeetCode 3082: Find the Sum of the Power of All Subsequences

**LeetCode Problem #3082 — Find the Sum of the Power of All Subsequences**
Solve LeetCode Find the Sum of the Power of All Subsequences using JavaScript and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Sum of the Power of All Subsequences |
| LeetCode | #3082 |
| Difficulty | Hard |
| Language | JavaScript |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` of length `n` and a **positive** integer `k`.

The **power** of an array of integers is defined as the number of subsequences with their sum **equal** to `k`.

Return *the **sum** of **power** of all subsequences of* `nums`*.*

Since the answer may be very large, return it **modulo** `10^9 + 7`.

## Constraints
- `1 <= n <= 100`
- `1 <= nums[i] <= 10^4`
- `1 <= k <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,2,3], k = 3`
- **Output:** `6`
- **Explanation:** There are `5` subsequences of nums with non-zero power: 

 
 The subsequence [

### Example 2
- **Input:** `nums = [2,3,3], k = 5`
- **Output:** `4`
- **Explanation:** There are `3` subsequences of nums with non-zero power: 

 
 The subsequence [

### Example 3
- **Input:** `nums = [1,2,3], k = 7`
- **Output:** `0`

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find the Sum of the Power of All Subsequences**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3], k = 3`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** There are `5` subsequences of nums with non-zero power: 

 
 The subsequence [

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
var sumOfPower = function(nums, k) {
    const MOD = 1000000007;

    const dp = new Array(k + 1).fill(0);

    dp[0] = 1;

    for (const num of nums) {
        for (let sum = k; sum >= 0; sum--) {

            dp[sum] = (2 * dp[sum]) % MOD;

            if (sum >= num) {
                dp[sum] = (dp[sum] + dp[sum - num]) % MOD;
            }
        }
    }

    return dp[k];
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
- [1835. Find XOR Sum of All Pairs Bitwise AND](../../1501-2000/1835-find-xor-sum-of-all-pairs-bitwise-and/)
- [3318. Find X-Sum of All K-Long Subarrays I](../../3001-3500/3318-find-x-sum-of-all-k-long-subarrays-i/)
- [3321. Find X-Sum of All K-Long Subarrays II](../../3001-3500/3321-find-x-sum-of-all-k-long-subarrays-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-sum-of-the-power-of-all-subsequences/)
