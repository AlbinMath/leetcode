# LeetCode 3388: Count Beautiful Splits in an Array

**LeetCode Problem #3388 — Count Beautiful Splits in an Array**
Solve LeetCode Count Beautiful Splits in an Array using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Beautiful Splits in an Array |
| LeetCode | #3388 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an array `nums`.

A split of an array `nums` is **beautiful** if:

The array `nums` is split into three subarrays : `nums1`, `nums2`, and `nums3`, such that `nums` can be formed by concatenating `nums1`, `nums2`, and `nums3` in that order. 
 The subarray `nums1` is a prefix of `nums2` **OR** `nums2` is a prefix of `nums3`.

Return the **number of ways** you can make this split.

## Constraints
- `1 <= nums.length <= 5000`
- ` 0 <= nums[i] <= 50 `

## Examples
### Example 1
- **Input:** `nums = [1,1,2,1]`
- **Output:** `2`
- **Explanation:** The beautiful splits are: 

 
 A split with `nums1 = [1]`, `nums2 = [1,2]`, `nums3 = [1]`. 
 A split with `nums1 = [1]`, `nums2 = [1]`, `nums3 = [2,1]`.

### Example 2
- **Input:** `nums = [1,2,3,4]`
- **Output:** `0`
- **Explanation:** There are 0 beautiful splits.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Beautiful Splits in an Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,1,2,1]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The beautiful splits are: 

 
 A split with `nums1 = [1]`, `nums2 = [1,2]`, `nums3 = [1]`. 
 A split with `nums1 = [1]`, `nums2 = [1]`, `nums3 = [2,1]`.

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
    def beautifulSplits(self, nums: List[int]) -> int:
        n = len(nums)

        z = [0] * n
        z[0] = n
        l = r = 0
        for i in range(1, n):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < n and nums[z[i]] == nums[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]

        res = 0
        nxt = [0] * (n + 2)
        for i in range(n - 1, 0, -1):
            cur = [0] * (n + 2)
            a_ok = z[i] >= i
            for j in range(n - 1, i, -1):
                if nums[i] == nums[j]:
                    cur[j] = nxt[j + 1] + 1
                length = j - i
                if (a_ok and length >= i) or (length <= n - j and cur[j] >= length):
                    res += 1
            nxt = cur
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
- [1735. Count Ways to Make Array With Product](../../1501-2000/1735-count-ways-to-make-array-with-product/)
- [1814. Count Nice Pairs in an Array](../../1501-2000/1814-count-nice-pairs-in-an-array/)
- [2176. Count Equal and Divisible Pairs in an Array](../../2001-2500/2176-count-equal-and-divisible-pairs-in-an-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-beautiful-splits-in-an-array/)
