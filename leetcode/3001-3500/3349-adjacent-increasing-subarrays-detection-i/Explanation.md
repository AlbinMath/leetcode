# LeetCode 3349: Adjacent Increasing Subarrays Detection I

**LeetCode Problem #3349 — Adjacent Increasing Subarrays Detection I**
Solve LeetCode Adjacent Increasing Subarrays Detection I using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Adjacent Increasing Subarrays Detection I |
| LeetCode | #3349 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given an array `nums` of `n` integers and an integer `k`, determine whether there exist **two** **adjacent** subarrays of length `k` such that both subarrays are **strictly** **increasing**. Specifically, check if there are **two** subarrays starting at indices `a` and `b` (`a < b`), where:

Both subarrays `nums[a..a + k - 1]` and `nums[b..b + k - 1]` are **strictly increasing**. 
 The subarrays must be **adjacent**, meaning `b = a + k`.

Return `true` if it is *possible* to find **two **such subarrays, and `false` otherwise.

## Constraints
- `2 <= nums.length <= 100`
- `1 < 2 * k <= nums.length`
- `-1000 <= nums[i] <= 1000`

## Examples
### Example 1
- **Input:** `nums = [2,5,7,8,9,2,3,4,3,1], k = 3`
- **Output:** `true`
- **Explanation:** The subarray starting at index `2` is `[7, 8, 9]`, which is strictly increasing. 
 The subarray starting at index `5` is `[2, 3, 4]`, which is also strictly increasing. 
 These two subarrays are adjacent, so the result is `true`.

### Example 2
- **Input:** `nums = [1,2,3,4,4,4,4,5,6,7], k = 5`
- **Output:** `false`

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Adjacent Increasing Subarrays Detection I**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,5,7,8,9,2,3,4,3,1], k = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The subarray starting at index `2` is `[7, 8, 9]`, which is strictly increasing. 
 The subarray starting at index `5` is `[2, 3, 4]`, which is also strictly increasing. 
 These two subarrays are adjacent, so the result is `true`.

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
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        inc = [1] * n
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                inc[i] = inc[i - 1] + 1
        for a in range(n - 2 * k + 1):
            if inc[a + k - 1] >= k and inc[a + 2 * k - 1] >= k:
                return True
        return False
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
- [3350. Adjacent Increasing Subarrays Detection II](../../3001-3500/3350-adjacent-increasing-subarrays-detection-ii/)
- [689. Maximum Sum of 3 Non-Overlapping Subarrays](../../0501-1000/0689-maximum-sum-of-3-non-overlapping-subarrays/)
- [795. Number of Subarrays with Bounded Maximum](../../0501-1000/0795-number-of-subarrays-with-bounded-maximum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/adjacent-increasing-subarrays-detection-i/)
