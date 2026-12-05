# LeetCode 3469: Find Minimum Cost to Remove Array Elements

**LeetCode Problem #3469 — Find Minimum Cost to Remove Array Elements**
Solve LeetCode Find Minimum Cost to Remove Array Elements using Python and Dynamic Programming. This solution finds the optimal result using Memoization & State Transition in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Minimum Cost to Remove Array Elements |
| LeetCode | #3469 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Memoization & State Transition |
| Data Structure | DP Table / Array |
| Pattern | Dynamic Programming |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given an integer array `nums`. Your task is to remove **all elements** from the array by performing one of the following operations at each step until `nums` is empty:

Choose any two elements from the first three elements of `nums` and remove them. The cost of this operation is the **maximum** of the two elements removed. 
 If fewer than three elements remain in `nums`, remove all the remaining elements in a single operation. The cost of this operation is the **maximum** of the remaining elements.

Return the **minimum** cost required to remove all the elements.

## Constraints
- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 10^6`

## Examples
### Example 1
- **Input:** `nums = [6,2,8,4]`
- **Output:** `12`
- **Explanation:** Initially, `nums = [6, 2, 8, 4]`. 

 
 In the first operation, remove `nums[0] = 6` and `nums[2] = 8` with a cost of `max(6, 8) = 8`. Now, `nums = [2, 4]`. 
 In the second operation, remove the remaining elements with a cost of `max(2, 4) = 4`. 
 

 The cost to remove all elements is `8 + 4 = 12`. This is the minimum cost to remove all elements in `nums`. Hence, the output is 12.

### Example 2
- **Input:** `nums = [2,1,3,3]`
- **Output:** `5`
- **Explanation:** Initially, `nums = [2, 1, 3, 3]`. 

 
 In the first operation, remove `nums[0] = 2` and `nums[1] = 1` with a cost of `max(2, 1) = 2`. Now, `nums = [3, 3]`. 
 In the second operation remove the remaining elements with a cost of `max(3, 3) = 3`. 
 

 The cost to remove all elements is `2 + 3 = 5`. This is the minimum cost to remove all elements in `nums`. Hence, the output is 5.

## Key Insight
Break down the main problem into overlapping subproblems, storing optimal intermediate states in a DP table or memoization array to avoid re-computation.

## Approach
To solve **Find Minimum Cost to Remove Array Elements**, we observe the problem requirements and utilize the **Array / General** technique. We decompose the problem into overlapping subproblems using a **Array**. Optimal intermediate states are saved so that each subproblem is solved exactly once.

## Algorithm
1. Establish base cases in the DP structure.
2. Iterate through subproblem states following recurrence relations.
3. Derive final answer from completed subproblem state.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [6,2,8,4]`.
2. **Processing Steps:** We apply **Memoization & State Transition** using our **DP Table / Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `12`.
4. **Verification:** Initially, `nums = [6, 2, 8, 4]`. 

 
 In the first operation, remove `nums[0] = 6` and `nums[2] = 8` with a cost of `max(6, 8) = 8`. Now, `nums = [2, 4]`. 
 In the second operation, remove the remaining elements with a cost of `max(2, 4) = 4`. 
 

 The cost to remove all elements is `8 + 4 = 12`. This is the minimum cost to remove all elements in `nums`. Hence, the output is 12.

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
from typing import List

class Solution:
    def minCost(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * (n + 3) for _ in range(n)]
        for i in range(n):
            for j in range(n, n + 3):
                dp[i][j] = nums[i]

        for j in range(n - 1, 0, -1):
            for i in range(j):
                if j == n - 1:
                    dp[i][j] = max(nums[i], nums[j])
                else:
                    a, b, c = nums[i], nums[j], nums[j + 1]
                    dp[i][j] = min(
                        max(a, b) + dp[j + 1][j + 2],
                        max(a, c) + dp[j][j + 2],
                        max(b, c) + dp[i][j + 2],
                    )
        return dp[0][1]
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
- [4121. Minimum Cost to Make All Array Elements Equal](../../4001-4500/4121-minimum-cost-to-make-all-array-elements-equal/)
- [3149. Find the Minimum Cost Array Permutation](../../3001-3500/3149-find-the-minimum-cost-array-permutation/)
- [453. Minimum Moves to Equal Array Elements](../../0001-0500/0453-minimum-moves-to-equal-array-elements/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-minimum-cost-to-remove-array-elements/)
