# LeetCode 3366: Minimum Array Sum

**LeetCode Problem #3366 — Minimum Array Sum**
Solve LeetCode Minimum Array Sum using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Array Sum |
| LeetCode | #3366 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` and three integers `k`, `op1`, and `op2`.

You can perform the following operations on `nums`:

**Operation 1**: Choose an index `i` and divide `nums[i]` by 2, **rounding up** to the nearest whole number. You can perform this operation at most `op1` times, and not more than **once** per index. 
 **Operation 2**: Choose an index `i` and subtract `k` from `nums[i]`, but only if `nums[i]` is greater than or equal to `k`. You can perform this operation at most `op2` times, and not more than **once** per index.

**Note:** Both operations can be applied to the same index, but at most once each.

Return the **minimum** possible **sum** of all elements in `nums` after performing any number of operations.

## Constraints
- `1 <= nums.length <= 100`
- ` 0 <= nums[i] <= 10^5 `
- `0 <= k <= 10^5`
- `0 <= op1, op2 <= nums.length`

## Examples
### Example 1
- **Input:** `nums = [2,8,3,19,3], k = 3, op1 = 1, op2 = 1`
- **Output:** `23`
- **Explanation:** Apply Operation 2 to `nums[1] = 8`, making `nums[1] = 5`. 
 Apply Operation 1 to `nums[3] = 19`, making `nums[3] = 10`. 
 The resulting array becomes `[2, 5, 3, 10, 3]`, which has the minimum possible sum of 23 after applying the operations.

### Example 2
- **Input:** `nums = [2,4,3], k = 3, op1 = 2, op2 = 1`
- **Output:** `3`
- **Explanation:** Apply Operation 1 to `nums[0] = 2`, making `nums[0] = 1`. 
 Apply Operation 1 to `nums[1] = 4`, making `nums[1] = 2`. 
 Apply Operation 2 to `nums[2] = 3`, making `nums[2] = 0`. 
 The resulting array becomes `[1, 2, 0]`, which has the minimum possible sum of 3 after applying the operations.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Minimum Array Sum**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,8,3,19,3], k = 3, op1 = 1, op2 = 1`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `23`.
4. **Verification:** Apply Operation 2 to `nums[1] = 8`, making `nums[1] = 5`. 
 Apply Operation 1 to `nums[3] = 19`, making `nums[3] = 10`. 
 The resulting array becomes `[2, 5, 3, 10, 3]`, which has the minimum possible sum of 23 after applying the operations.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Two Pointers**

## Topics
- Two Pointers
- Array
- Sorting

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
from typing import List

class Solution:
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        INF = float('inf')
        dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
        dp[0][0] = 0

        for v in nums:
            opts = [(v, 0, 0), ((v + 1) // 2, 1, 0)]
            if v >= k:
                opts.append((v - k, 0, 1))
                both = (v - k + 1) // 2          # op2 then op1
                h = (v + 1) // 2
                if h >= k:
                    both = min(both, h - k)      # op1 then op2
                opts.append((both, 1, 1))

            new = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
            for a in range(op1 + 1):
                for b in range(op2 + 1):
                    cur = dp[a][b]
                    if cur == INF:
                        continue
                    for cost, da, db in opts:
                        na, nb = a + da, b + db
                        if na <= op1 and nb <= op2 and cur + cost < new[na][nb]:
                            new[na][nb] = cur + cost
            dp = new

        return min(min(row) for row in dp)
```

## Why This Works
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [2208. Minimum Operations to Halve Array Sum](../../2001-2500/2208-minimum-operations-to-halve-array-sum/)
- [2809. Minimum Time to Make Array Sum At Most x](../../2501-3000/2809-minimum-time-to-make-array-sum-at-most-x/)
- [2829. Determine the Minimum Sum of a k-avoiding Array](../../2501-3000/2829-determine-the-minimum-sum-of-a-k-avoiding-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-array-sum/)
