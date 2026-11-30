# LeetCode 3409: Longest Subsequence With Decreasing Adjacent Difference

**LeetCode Problem #3409 — Longest Subsequence With Decreasing Adjacent Difference**
Solve LeetCode Longest Subsequence With Decreasing Adjacent Difference using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Subsequence With Decreasing Adjacent Difference |
| LeetCode | #3409 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an array of integers `nums`.

Your task is to find the length of the **longest** subsequence `seq` of `nums`, such that the **absolute differences** between* consecutive* elements form a **non-increasing sequence** of integers. In other words, for a subsequence `seq_0`, `seq_1`, `seq_2`, ..., `seq_m` of `nums`, `|seq_1 - seq_0| >= |seq_2 - seq_1| >= ... >= |seq_m - seq_m - 1|`.

Return the length of such a subsequence.

## Constraints
- `2 <= nums.length <= 10^4`
- `1 <= nums[i] <= 300`

## Examples
### Example 1
- **Input:** `nums = [16,6,3]`
- **Output:** `3`
- **Explanation:** The longest subsequence is `[16, 6, 3]` with the absolute adjacent differences `[10, 3]`.

### Example 2
- **Input:** `nums = [6,5,3,4,2,1]`
- **Output:** `4`
- **Explanation:** The longest subsequence is `[6, 4, 2, 1]` with the absolute adjacent differences `[2, 2, 1]`.

### Example 3
- **Input:** `nums = [10,20,10,19,10,20]`
- **Output:** `5`
- **Explanation:** The longest subsequence is `[10, 20, 10, 19, 10]` with the absolute adjacent differences `[10, 10, 9, 9]`.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Longest Subsequence With Decreasing Adjacent Difference**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [16,6,3]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The longest subsequence is `[16, 6, 3]` with the absolute adjacent differences `[10, 3]`.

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
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        M = 301
        dp = [[0] * M for _ in range(M)]
        ans = 1
        for x in nums:
            best = [1] * M  
            for v in range(1, M):
                if dp[v][0] == 0:
                    continue  
                d = abs(x - v)
                cand = dp[v][d] + 1
                if cand > best[d]:
                    best[d] = cand
            row = dp[x]
            for d in range(M - 1, -1, -1):
                if d + 1 < M and best[d + 1] > best[d]:
                    best[d] = best[d + 1]
                if best[d] > row[d]:
                    row[d] = best[d]
            ans = max(ans, row[0])
        return ans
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
- [2900. Longest Unequal Adjacent Groups Subsequence I](../../2501-3000/2900-longest-unequal-adjacent-groups-subsequence-i/)
- [2901. Longest Unequal Adjacent Groups Subsequence II](../../2501-3000/2901-longest-unequal-adjacent-groups-subsequence-ii/)
- [1218. Longest Arithmetic Subsequence of Given Difference](../../1001-1500/1218-longest-arithmetic-subsequence-of-given-difference/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-subsequence-with-decreasing-adjacent-difference/)
