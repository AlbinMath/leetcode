# LeetCode 3468: Find the Number of Copy Arrays

**LeetCode Problem #3468 — Find the Number of Copy Arrays**
Solve LeetCode Find the Number of Copy Arrays using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Number of Copy Arrays |
| LeetCode | #3468 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an array `original` of length `n` and a 2D array `bounds` of length `n x 2`, where `bounds[i] = [u_i, v_i]`.

You need to find the number of **possible** arrays `copy` of length `n` such that:

`(copy[i] - copy[i - 1]) == (original[i] - original[i - 1])` for `1 <= i <= n - 1`. 
 `u_i <= copy[i] <= v_i` for `0 <= i <= n - 1`.

Return the number of such arrays.

## Constraints
- `2 <= n == original.length <= 10^5`
- `1 <= original[i] <= 10^9`
- `bounds.length == n`
- `bounds[i].length == 2`
- `1 <= bounds[i][0] <= bounds[i][1] <= 10^9`

## Examples
### Example 1
- **Input:** `original = [1,2,3,4], bounds = [[1,2],[2,3],[3,4],[4,5]]`
- **Output:** `2`
- **Explanation:** The possible arrays are: 

 
 `[1, 2, 3, 4]` 
 `[2, 3, 4, 5]`

### Example 2
- **Input:** `original = [1,2,3,4], bounds = [[1,10],[2,9],[3,8],[4,7]]`
- **Output:** `4`
- **Explanation:** The possible arrays are: 

 
 `[1, 2, 3, 4]` 
 `[2, 3, 4, 5]` 
 `[3, 4, 5, 6]` 
 `[4, 5, 6, 7]`

### Example 3
- **Input:** `original = [1,2,1,2], bounds = [[1,1],[2,3],[3,3],[2,3]]`
- **Output:** `0`
- **Explanation:** No array is possible.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Number of Copy Arrays**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `original = [1,2,3,4], bounds = [[1,2],[2,3],[3,4],[4,5]]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The possible arrays are: 

 
 `[1, 2, 3, 4]` 
 `[2, 3, 4, 5]`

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
from typing import List

class Solution:
    def countArrays(self, original: List[int], bounds: List[List[int]]) -> int:
        lo = float('-inf')
        hi = float('inf')
        for o, (u, v) in zip(original, bounds):
            lo = max(lo, u - o)
            hi = min(hi, v - o)
        return max(0, hi - lo + 1)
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
- [996. Number of Squareful Arrays](../../0501-1000/0996-number-of-squareful-arrays/)
- [1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](../../1001-1500/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)
- [1385. Find the Distance Value Between Two Arrays](../../1001-1500/1385-find-the-distance-value-between-two-arrays/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-number-of-copy-arrays/)
