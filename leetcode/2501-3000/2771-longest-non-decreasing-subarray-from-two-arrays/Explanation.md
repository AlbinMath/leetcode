# LeetCode 2771: Longest Non-decreasing Subarray From Two Arrays

**LeetCode Problem #2771 — Longest Non-decreasing Subarray From Two Arrays**
Solve LeetCode Longest Non-decreasing Subarray From Two Arrays using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Non-decreasing Subarray From Two Arrays |
| LeetCode | #2771 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two **0-indexed** integer arrays `nums1` and `nums2` of length `n`.

Let's define another **0-indexed** integer array, `nums3`, of length `n`. For each index `i` in the range `[0, n - 1]`, you can assign either `nums1[i]` or `nums2[i]` to `nums3[i]`.

Your task is to maximize the length of the **longest non-decreasing subarray** in `nums3` by choosing its values optimally.

Return *an integer representing the length of the **longest non-decreasing** subarray in* `nums3`.

**Note: **A **subarray** is a contiguous **non-empty** sequence of elements within an array.

## Constraints
- `1 <= nums1.length == nums2.length == n <= 10^5`
- `1 <= nums1[i], nums2[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums1 = [2,3,1], nums2 = [1,2,1]`
- **Output:** `2`
- **Explanation:** One way to construct nums3 is: 
nums3 = [nums1[0], nums2[1], nums2[2]] => [2,2,1]. 
The subarray starting from index 0 and ending at index 1, [2,2], forms a non-decreasing subarray of length 2. 
We can show that 2 is the maximum achievable length.

### Example 2
- **Input:** `nums1 = [1,3,2,1], nums2 = [2,2,3,4]`
- **Output:** `4`
- **Explanation:** One way to construct nums3 is: 
nums3 = [nums1[0], nums2[1], nums2[2], nums2[3]] => [1,2,3,4]. 
The entire array forms a non-decreasing subarray of length 4, making it the maximum achievable length.

### Example 3
- **Input:** `nums1 = [1,1], nums2 = [2,2]`
- **Output:** `2`
- **Explanation:** One way to construct nums3 is: 
nums3 = [nums1[0], nums1[1]] => [1,1]. 
The entire array forms a non-decreasing subarray of length 2, making it the maximum achievable length.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Longest Non-decreasing Subarray From Two Arrays**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums1 = [2,3,1], nums2 = [1,2,1]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** One way to construct nums3 is: 
nums3 = [nums1[0], nums2[1], nums2[2]] => [2,2,1]. 
The subarray starting from index 0 and ending at index 1, [2,2], forms a non-decreasing subarray of length 2. 
We can show that 2 is the maximum achievable length.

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
    def maxNonDecreasingLength(self, nums1: List[int], nums2: List[int]) -> int:
        a = b = best = 1
        for i in range(1, len(nums1)):
            na = nb = 1
            if nums1[i - 1] <= nums1[i]:
                na = max(na, a + 1)
            if nums2[i - 1] <= nums1[i]:
                na = max(na, b + 1)
            if nums1[i - 1] <= nums2[i]:
                nb = max(nb, a + 1)
            if nums2[i - 1] <= nums2[i]:
                nb = max(nb, b + 1)
            a, b = na, nb
            best = max(best, a, b)
        return best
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
- [3738. Longest Non-Decreasing Subarray After Replacing at Most One Element](../../3501-4000/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element/)
- [3105. Longest Strictly Increasing or Strictly Decreasing Subarray](../../3001-3500/3105-longest-strictly-increasing-or-strictly-decreasing-subarray/)
- [1477. Find Two Non-overlapping Sub-arrays Each With Target Sum](../../1001-1500/1477-find-two-non-overlapping-sub-arrays-each-with-target-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-non-decreasing-subarray-from-two-arrays/)
