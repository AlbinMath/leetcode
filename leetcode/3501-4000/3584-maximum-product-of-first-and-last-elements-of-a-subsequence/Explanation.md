# LeetCode 3584: Maximum Product of First and Last Elements of a Subsequence

**LeetCode Problem #3584 — Maximum Product of First and Last Elements of a Subsequence**
Solve LeetCode Maximum Product of First and Last Elements of a Subsequence using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Product of First and Last Elements of a Subsequence |
| LeetCode | #3584 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` and an integer `m`.

Return the **maximum** product of the first and last elements of any ** subsequence ** of `nums` of size `m`.

## Constraints
- `1 <= nums.length <= 10^5`
- `-10^5 <= nums[i] <= 10^5`
- `1 <= m <= nums.length`

## Examples
### Example 1
- **Input:** `nums = [-1,-9,2,3,-2,-3,1], m = 1`
- **Output:** `81`
- **Explanation:** The subsequence `[-9]` has the largest product of the first and last elements: `-9 * -9 = 81`. Therefore, the answer is 81.

### Example 2
- **Input:** `nums = [1,3,-5,5,6,-4], m = 3`
- **Output:** `20`
- **Explanation:** The subsequence `[-5, 6, -4]` has the largest product of the first and last elements.

### Example 3
- **Input:** `nums = [2,-1,2,-6,5,2,-5,7], m = 2`
- **Output:** `35`
- **Explanation:** The subsequence `[5, 7]` has the largest product of the first and last elements.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Maximum Product of First and Last Elements of a Subsequence**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [-1,-9,2,3,-2,-3,1], m = 1`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `81`.
4. **Verification:** The subsequence `[-9]` has the largest product of the first and last elements: `-9 * -9 = 81`. Therefore, the answer is 81.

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
    def maximumProduct(self, nums, m):
        n = len(nums)
        mx = float('-inf')
        mn = float('inf')
        ans = float('-inf')
        for j in range(m - 1, n):
            i = j - m + 1
            mx = max(mx, nums[i])
            mn = min(mn, nums[i])
            ans = max(ans, nums[j] * mx, nums[j] * mn)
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
- [1464. Maximum Product of Two Elements in an Array](../../1001-1500/1464-maximum-product-of-two-elements-in-an-array/)
- [3165. Maximum Sum of Subsequence With Non-adjacent Elements](../../3001-3500/3165-maximum-sum-of-subsequence-with-non-adjacent-elements/)
- [3732. Maximum Product of Three Elements After One Replacement](../../3501-4000/3732-maximum-product-of-three-elements-after-one-replacement/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-product-of-first-and-last-elements-of-a-subsequence/)
