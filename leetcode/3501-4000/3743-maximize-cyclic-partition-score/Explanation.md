# LeetCode 3743: Maximize Cyclic Partition Score

**LeetCode Problem #3743 — Maximize Cyclic Partition Score**
Solve LeetCode Maximize Cyclic Partition Score using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Maximize Cyclic Partition Score |
| LeetCode | #3743 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **cyclic** array `nums` and an integer `k`.

**Partition** `nums` into **at most** `k`** ** subarrays . As `nums` is cyclic, these subarrays may wrap around from the end of the array back to the beginning.

The **range** of a subarray is the difference between its **maximum** and **minimum** values. The **score** of a partition is the sum of subarray **ranges**.

Return the **maximum** possible **score** among all cyclic partitions.

## Constraints
- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 10^9`
- `1 <= k <= nums.length`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,3], k = 2`
- **Output:** `3`
- **Explanation:** Partition `nums` into `[2, 3]` and `[3, 1]` (wrapped around). 
 The range of `[2, 3]` is `max(2, 3) - min(2, 3) = 3 - 2 = 1`. 
 The range of `[3, 1]` is `max(3, 1) - min(3, 1) = 3 - 1 = 2`. 
 The score is `1 + 2 = 3`.

### Example 2
- **Input:** `nums = [1,2,3,3], k = 1`
- **Output:** `2`
- **Explanation:** Partition `nums` into `[1, 2, 3, 3]`. 
 The range of `[1, 2, 3, 3]` is `max(1, 2, 3, 3) - min(1, 2, 3, 3) = 3 - 1 = 2`. 
 The score is 2.

### Example 3
- **Input:** `nums = [1,2,3,3], k = 4`
- **Output:** `3`
- **Explanation:** Identical to

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Maximize Cyclic Partition Score**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,3], k = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** Partition `nums` into `[2, 3]` and `[3, 1]` (wrapped around). 
 The range of `[2, 3]` is `max(2, 3) - min(2, 3) = 3 - 2 = 1`. 
 The range of `[3, 1]` is `max(3, 1) - min(3, 1) = 3 - 1 = 2`. 
 The score is `1 + 2 = 3`.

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
import numpy as np

class Solution:
    def maximumScore(self, nums, k):
        n = len(nums)
        s = nums.index(max(nums))
        NEG = -10**18

        def solve(arr):
            A = np.zeros(k + 1, dtype=np.int64)
            B = np.full(k + 1, NEG, dtype=np.int64)
            C = np.full(k + 1, NEG, dtype=np.int64)
            for x in arr:
                sh = np.empty(k + 1, dtype=np.int64)
                sh[0] = NEG
                sh[1:] = A[:-1]
                nA = np.maximum(A, np.maximum(B + x, C - x))
                nB = np.maximum(B, sh - x)
                nC = np.maximum(C, sh + x)
                A, B, C = nA, nB, nC
            return int(A[k])

        r1 = nums[s:] + nums[:s]          
        t = (s + 1) % n
        r2 = nums[t:] + nums[:t]          
        return max(solve(r1), solve(r2))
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
- [1799. Maximize Score After N Operations](../../1501-2000/1799-maximize-score-after-n-operations/)
- [2587. Rearrange Array to Maximize Prefix Score](../../2501-3000/2587-rearrange-array-to-maximize-prefix-score/)
- [2786. Visit Array Positions to Maximize Score](../../2501-3000/2786-visit-array-positions-to-maximize-score/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/maximize-cyclic-partition-score/)
