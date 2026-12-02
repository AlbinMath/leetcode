# LeetCode 4128: Weighted Range Sum Queries

**LeetCode Problem #4128 — Weighted Range Sum Queries**
Solve LeetCode Weighted Range Sum Queries using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Weighted Range Sum Queries |
| LeetCode | #4128 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n` and a 2D integer array `queries`.

Process the queries in order:

`[1, idx_i, val_i]`: Set `nums[idx_i]` to `val_i`. 
 `[2, l_i, r_i]`: Calculate the **weighted sum** of the ** subarray ** from `l_i` to `r_i` (inclusive): 
 `nums[l_i] + 2 * nums[l_i + 1] + ... + (r_i - l_i + 1) * nums[r_i]`. 
 
 Return an integer array containing the results of all type 2 queries in order.

## Constraints
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 10^5`
- `1 <= queries.length <= 10^5`
- `queries[i] = [1, idx_i, val_i]` or `queries[i] = [2, l_i, r_i]`
- `0 <= idx_i <= n - 1`
- `1 <= val_i <= 10^5`
- `0 <= l_i <= r_i <= n - 1`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4,5], queries = [[2,0,2],[1,2,6],[2,1,3],[2,3,4]]`
- **Output:** `[14,26,14]`
- **Explanation:** i 
 queries[i] 
 Action 
 nums 
 Result 
 
 
 0 
 [2, 0, 2] 
 1*1 + 2*2 + 3*3 = 14 
 [1, 2, 3, 4, 5] 
 14 
 
 
 1 
 [1, 2, 6] 
 Update nums[2] = 6 
 [1, 2, 6, 4, 5] 
 - 
 
 
 2 
 [2, 1, 3] 
 1*2 + 2*6 + 3*4 = 26 
 [1, 2, 6, 4, 5] 
 26 
 
 
 3 
 [2, 3, 4] 
 1*4 + 2*5 = 14 
 [1, 2, 6, 4, 5] 
 14 
 
 
 

 Thus, `answer = [14, 26, 14]`.

### Example 2
- **Input:** `nums = [10,20], queries = [[1,0,5],[1,1,15]]`
- **Output:** `[]`
- **Explanation:** i 
 queries[i] 
 Action 
 nums 
 Result 
 
 
 0 
 [1, 0, 5] 
 Update nums[0] = 5 
 [5, 20] 
 - 
 
 
 1 
 [1, 1, 15] 
 Update nums[1] = 15 
 [5, 15] 
 - 
 
 
 

 Thus, `answer = []`.

### Example 3
- **Input:** `nums = [2,3,3,6], queries = [[2,0,3],[2,3,3],[1,3,4],[2,0,3],[2,1,3]]`
- **Output:** `[41,6,33,21]`
- **Explanation:** i 
 queries[i] 
 Action 
 nums 
 Result 
 
 
 0 
 [2, 0, 3] 
 1*2 + 2*3 + 3*3 + 4*6 = 41 
 [2, 3, 3, 6] 
 41 
 
 
 1 
 [2, 3, 3] 
 1*6 = 6 
 [2, 3, 3, 6] 
 6 
 
 
 2 
 [1, 3, 4] 
 Update nums[3] = 4 
 [2, 3, 3, 4] 
 - 
 
 
 3 
 [2, 0, 3] 
 1*2 + 2*3 + 3*3 + 4*4 = 33 
 [2, 3, 3, 4] 
 33 
 
 
 4 
 [2, 1, 3] 
 1*3 + 2*3 + 3*4 = 21 
 [2, 3, 3, 4] 
 21 
 
 
 

 Thus, `answer = [41, 6, 33, 21]`.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Weighted Range Sum Queries**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4,5], queries = [[2,0,2],[1,2,6],[2,1,3],[2,3,4]]`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[14,26,14]`.
4. **Verification:** i 
 queries[i] 
 Action 
 nums 
 Result 
 
 
 0 
 [2, 0, 2] 
 1*1 + 2*2 + 3*3 = 14 
 [1, 2, 3, 4, 5] 
 14 
 
 
 1 
 [1, 2, 6] 
 Update nums[2] = 6 
 [1, 2, 6, 4, 5] 
 - 
 
 
 2 
 [2, 1, 3] 
 1*2 + 2*6 + 3*4 = 26 
 [1, 2, 6, 4, 5] 
 26 
 
 
 3 
 [2, 3, 4] 
 1*4 + 2*5 = 14 
 [1, 2, 6, 4, 5] 
 14 
 
 
 

 Thus, `answer = [14, 26, 14]`.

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
class Solution:
    def rangeWeightedSum(self, nums, queries):
        n = len(nums)
        t1 = [0] * (n + 1)  # sum of nums[i]
        t2 = [0] * (n + 1)  # sum of i * nums[i]

        def add(t, i, v):
            i += 1
            while i <= n:
                t[i] += v
                i += i & -i

        def pref(t, i):  # sum over [0, i)
            s = 0
            while i > 0:
                s += t[i]
                i -= i & -i
            return s

        # O(n) build
        for i, x in enumerate(nums):
            t1[i + 1] += x
            t2[i + 1] += i * x
        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                t1[j] += t1[i]
                t2[j] += t2[i]

        res = []
        for q in queries:
            if q[0] == 1:
                idx, val = q[1], q[2]
                d = val - nums[idx]
                if d:
                    nums[idx] = val
                    add(t1, idx, d)
                    add(t2, idx, d * idx)
            else:
                l, r = q[1], q[2]
                s1 = pref(t1, r + 1) - pref(t1, l)
                s2 = pref(t2, r + 1) - pref(t2, l)
                res.append(s2 - (l - 1) * s1)
        return res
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
- [3887. Incremental Even-Weighted Cycle Queries](../../3501-4000/3887-incremental-even-weighted-cycle-queries/)
- [4015. Weighted Sum of a Tree](../../4001-4500/4015-weighted-sum-of-a-tree/)
- [985. Sum of Even Numbers After Queries](../../0501-1000/0985-sum-of-even-numbers-after-queries/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/weighted-range-sum-queries/)
