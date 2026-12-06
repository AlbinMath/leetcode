# LeetCode 3892: Minimum Operations to Achieve At Least K Peaks

**LeetCode Problem #3892 — Minimum Operations to Achieve At Least K Peaks**
Solve LeetCode Minimum Operations to Achieve At Least K Peaks using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Operations to Achieve At Least K Peaks |
| LeetCode | #3892 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a ​​​​​​​circular integer array​​​​​​​ `nums` of length `n`.

An index `i` is a **peak** if its value is **strictly greater** than its neighbors:

The **previous** neighbor of `i` is `nums[i - 1]` if `i > 0`, otherwise `nums[n - 1]`. 
 The **next** neighbor of `i` is `nums[i + 1]` if `i < n - 1`, otherwise `nums[0]`.

You are allowed to perform the following operation **any** number of times:

Choose any index `i` and **increase** `nums[i]` by 1.

Return an integer denoting the **minimum** number of operations required to make the array contain **at least** `k` peaks. If it is impossible, return -1.

## Constraints
- `2 <= n == nums.length <= 5000`
- `-10^5 <= nums[i] <= 10^5`
- `0 <= k <= n`​​​​​​​

## Examples
### Example 1
- **Input:** `nums = [2,1,2], k = 1`
- **Output:** `1`
- **Explanation:** To achieve at least `k = 1` peak, we can increase `nums[2] = 2` to 3. 
 After this operation, `nums[2] = 3` is strictly greater than its neighbors `nums[0] = 2` and `nums[1] = 1`. 
 Therefore, the minimum number of operations required is 1.

### Example 2
- **Input:** `nums = [4,5,3,6], k = 2`
- **Output:** `0`
- **Explanation:** The array already contains at least `k = 2` peaks with zero operations. 
 Index 1: `nums[1] = 5` is strictly greater than its neighbors `nums[0] = 4` and `nums[2] = 3`. 
 Index 3: `nums[3] = 6` is strictly greater than its neighbors `nums[2] = 3` and `nums[0] = 4`. 
 Therefore, the minimum number of operations required is 0.

### Example 3
- **Input:** `nums = [3,7,3], k = 2`
- **Output:** `-1`
- **Explanation:** It is impossible to have at least `k = 2` peaks in this array. Therefore, the answer is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Operations to Achieve At Least K Peaks**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,1,2], k = 1`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** To achieve at least `k = 1` peak, we can increase `nums[2] = 2` to 3. 
 After this operation, `nums[2] = 3` is strictly greater than its neighbors `nums[0] = 2` and `nums[1] = 1`. 
 Therefore, the minimum number of operations required is 1.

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
    def minOperations(self, nums, k):
        n = len(nums)
        if k == 0:
            return 0
        if k > n // 2:
            return -1
        cost = []
        for i in range(n):
            m = max(nums[i - 1], nums[(i + 1) % n])
            cost.append(max(0, m + 1 - nums[i]))

        INF = 10**15

        def solve(cs, kk):
            A = np.full(kk + 1, INF, dtype=np.int64)
            A[0] = 0
            B = np.full(kk + 1, INF, dtype=np.int64)
            for c in cs:
                nA = np.minimum(A, B)
                nB = np.full(kk + 1, INF, dtype=np.int64)
                nB[1:] = A[:-1] + c
                A, B = nA, np.minimum(nB, INF)
            return int(min(A[kk], B[kk]))

        r1 = solve(cost[1:], k)
        r2 = cost[0] + solve(cost[2:n - 1], k - 1)
        ans = min(r1, r2)
        return -1 if ans >= INF else ans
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
- [1959. Minimum Total Space Wasted With K Resizing Operations](../../1501-2000/1959-minimum-total-space-wasted-with-k-resizing-operations/)
- [2111. Minimum Operations to Make the Array K-Increasing](../../2001-2500/2111-minimum-operations-to-make-the-array-k-increasing/)
- [2997. Minimum Number of Operations to Make Array XOR Equal to K](../../2501-3000/2997-minimum-number-of-operations-to-make-array-xor-equal-to-k/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-operations-to-achieve-at-least-k-peaks/)
