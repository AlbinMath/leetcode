# LeetCode 3489: Zero Array Transformation IV

**LeetCode Problem #3489 — Zero Array Transformation IV**
Solve LeetCode Zero Array Transformation IV using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Zero Array Transformation IV |
| LeetCode | #3489 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n` and a 2D array `queries`, where `queries[i] = [l_i, r_i, val_i]`.

Each `queries[i]` represents the following action on `nums`:

Select a subset of indices in the range `[l_i, r_i]` from `nums`. 
 Decrement the value at each selected index by **exactly** `val_i`.

A **Zero Array** is an array with all its elements equal to 0.

Return the **minimum** possible **non-negative** value of `k`, such that after processing the first `k` queries in **sequence**, `nums` becomes a **Zero Array**. If no such `k` exists, return -1.

## Constraints
- `1 <= nums.length <= 10`
- `0 <= nums[i] <= 1000`
- `1 <= queries.length <= 1000`
- `queries[i] = [l_i, r_i, val_i]`
- `0 <= l_i <= r_i < nums.length`
- `1 <= val_i <= 10`

## Examples
### Example 1
- **Input:** `nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]`
- **Output:** `2`

### Example 2
- **Input:** `nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]`
- **Output:** `-1`
- **Explanation:** It is impossible to make nums a Zero Array even after all the queries.

### Example 3
- **Input:** `nums = [1,2,3,2,1], queries = [[0,1,1],[1,2,1],[2,3,2],[3,4,1],[4,4,1]]`
- **Output:** `4`

### Example 4
- **Input:** `nums = [1,2,3,2,6], queries = [[0,1,1],[0,2,1],[1,4,2],[4,4,4],[3,4,1],[4,4,5]]`
- **Output:** `4`

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Zero Array Transformation IV**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        if all(x == 0 for x in nums):
            return 0
        mask = [1] * n
        limits = [(1 << (x + 1)) - 1 for x in nums]
        for k, (l, r, v) in enumerate(queries, 1):
            for i in range(l, r + 1):
                mask[i] = (mask[i] | (mask[i] << v)) & limits[i]
            if all((mask[i] >> nums[i]) & 1 for i in range(n)):
                return k
        return -1
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [3355. Zero Array Transformation I](../../3001-3500/3355-zero-array-transformation-i/)
- [3356. Zero Array Transformation II](../../3001-3500/3356-zero-array-transformation-ii/)
- [3362. Zero Array Transformation III](../../3001-3500/3362-zero-array-transformation-iii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/zero-array-transformation-iv/)
