# LeetCode 2012: Sum of Beauty in the Array

**LeetCode Problem #2012 — Sum of Beauty in the Array**
Solve LeetCode Sum of Beauty in the Array using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Sum of Beauty in the Array |
| LeetCode | #2012 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** integer array `nums`. For each index `i` (`1 <= i <= nums.length - 2`) the **beauty** of `nums[i]` equals:

`2`, if `nums[j] < nums[i] < nums[k]`, for **all** `0 <= j < i` and for **all** `i < k <= nums.length - 1`. 
 `1`, if `nums[i - 1] < nums[i] < nums[i + 1]`, and the previous condition is not satisfied. 
 `0`, if none of the previous conditions holds.

Return* the **sum of beauty** of all *`nums[i]`* where *`1 <= i <= nums.length - 2`.

## Constraints
- `3 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [1,2,3]`
- **Output:** `2`
- **Explanation:** For each index i in the range 1 <= i <= 1:
- The beauty of nums[1] equals 2.

### Example 2
- **Input:** `nums = [2,4,6,4]`
- **Output:** `1`
- **Explanation:** For each index i in the range 1 <= i <= 2:
- The beauty of nums[1] equals 1.
- The beauty of nums[2] equals 0.

### Example 3
- **Input:** `nums = [3,2,1]`
- **Output:** `0`
- **Explanation:** For each index i in the range 1 <= i <= 1:
- The beauty of nums[1] equals 0.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Sum of Beauty in the Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** For each index i in the range 1 <= i <= 1:
- The beauty of nums[1] equals 2.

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
    def sumOfBeauties(self, nums: List[int]) -> int:
        n = len(nums)
        suf_min = [0] * n
        suf_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf_min[i] = min(nums[i], suf_min[i + 1])

        res = 0
        pre_max = nums[0]
        for i in range(1, n - 1):
            if pre_max < nums[i] < suf_min[i + 1]:
                res += 2
            elif nums[i - 1] < nums[i] < nums[i + 1]:
                res += 1
            pre_max = max(pre_max, nums[i])
        return res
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
- [1781. Sum of Beauty of All Substrings](../../1501-2000/1781-sum-of-beauty-of-all-substrings/)
- [2527. Find Xor-Beauty of Array](../../2501-3000/2527-find-xor-beauty-of-array/)
- [2779. Maximum Beauty of an Array After Applying Operation](../../2501-3000/2779-maximum-beauty-of-an-array-after-applying-operation/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/sum-of-beauty-in-the-array/)
