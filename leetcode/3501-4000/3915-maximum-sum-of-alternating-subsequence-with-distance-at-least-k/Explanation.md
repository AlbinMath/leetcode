# LeetCode 3915: Maximum Sum of Alternating Subsequence With Distance at Least K

**LeetCode Problem #3915 — Maximum Sum of Alternating Subsequence With Distance at Least K**
Solve LeetCode Maximum Sum of Alternating Subsequence With Distance at Least K using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximum Sum of Alternating Subsequence With Distance at Least K |
| LeetCode | #3915 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums` of length `n` and an integer `k`.

Pick a ** subsequence ** with indices `0 <= i_1 < i_2 < ... < i_m < n` such that:

For every `1 <= t < m`, `i_t+1 - i_t >= k`. 
 The selected values form a **strictly alternating** sequence. In other words, either:
 
 `nums[i_1] < nums[i_2] > nums[i_3] < ...`, or 
 `nums[i_1] > nums[i_2] < nums[i_3] > ...`

A **subsequence** of length 1 is also considered **strictly** alternating. The score of a **valid** subsequence is the **sum** of its selected values.

Return an integer denoting the **maximum** possible **score** of a valid subsequence.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^5`
- `1 <= k <= n`

## Examples
### Example 1
- **Input:** `nums = [5,4,2], k = 2`
- **Output:** `7`
- **Explanation:** An optimal choice is indices `[0, 2]`, which gives values `[5, 2]`. 

 
 The distance condition holds because `2 - 0 = 2 >= k`. 
 The values are strictly alternating because `5 > 2`. 
 

 The score is `5 + 2 = 7`.

### Example 2
- **Input:** `nums = [3,5,4,2,4], k = 1`
- **Output:** `14`
- **Explanation:** An optimal choice is indices `[0, 1, 3, 4]`, which gives values `[3, 5, 2, 4]`. 

 
 The distance condition holds because each pair of consecutive chosen indices differs by at least `k = 1`. 
 The values are strictly alternating since `3 < 5 > 2 < 4`. 
 

 The score is `3 + 5 + 2 + 4 = 14`.

### Example 3
- **Input:** `nums = [5], k = 1`
- **Output:** `5`
- **Explanation:** The only valid subsequence is `[5]`. A subsequence with 1 element is always strictly alternating, so the score is 5.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Maximum Sum of Alternating Subsequence With Distance at Least K**, we observe the problem requirements and utilize the **Dynamic Programming** technique. We decompose the problem into overlapping subproblems using a **DP Table / Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5,4,2], k = 2`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `7`.
4. **Verification:** An optimal choice is indices `[0, 2]`, which gives values `[5, 2]`. 

 
 The distance condition holds because `2 - 0 = 2 >= k`. 
 The values are strictly alternating because `5 > 2`. 
 

 The score is `5 + 2 = 7`.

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
    def maxAlternatingSum(self, nums, k):
        n = len(nums)
        M = max(nums)
        NEG = float('-inf')

        def make():
            return [NEG] * (M + 2)

        def upd(t, i, v):
            while i <= M:
                if t[i] < v:
                    t[i] = v
                i += i & -i

        def qry(t, i):
            r = NEG
            while i > 0:
                if t[i] > r:
                    r = t[i]
                i -= i & -i
            return r

        bd = make()  
        bu = make() 
        up = [0] * n
        down = [0] * n
        ans = NEG
        for i in range(n):
            j = i - k
            if j >= 0:
                upd(bd, nums[j], down[j])
                upd(bu, M + 1 - nums[j], up[j])
            v = nums[i]
            a = qry(bd, v - 1)
            b = qry(bu, M - v)
            up[i] = v + max(0, a)
            down[i] = v + max(0, b)
            ans = max(ans, up[i], down[i])
        return int(ans)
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
- [3509. Maximum Product of Subsequences With an Alternating Sum Equal to K](../../3501-4000/3509-maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/)
- [1911. Maximum Alternating Subsequence Sum](../../1501-2000/1911-maximum-alternating-subsequence-sum/)
- [3443. Maximum Manhattan Distance After K Changes](../../3001-3500/3443-maximum-manhattan-distance-after-k-changes/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/)
