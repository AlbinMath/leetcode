# LeetCode 3940: Limit Occurrences in Sorted Array

**LeetCode Problem #3940 — Limit Occurrences in Sorted Array**
Solve LeetCode Limit Occurrences in Sorted Array using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Limit Occurrences in Sorted Array |
| LeetCode | #3940 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **sorted** integer array `nums` and an integer `k`.

Return an array such that each **distinct** element appears **at most** `k` times, while preserving the relative order of the elements in `nums`.

Note: If a distinct element appears **at least** `k` times, then it must appear **exactly** `k` times in the resulting array.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums` is sorted in non-decreasing order.
- `1 <= k <= nums.length`
- Can you solve this in-place using O(1) extra space?
- Note that the space used for returning or resizing the result does not count toward the space complexity mentioned above, as some languages do not support in-place resizing.

## Examples
### Example 1
- **Input:** `nums = [1,1,1,2,2,3], k = 2`
- **Output:** `[1,1,2,2,3]`
- **Explanation:** Each element can appear at most 2 times. 

 
 The element 1 appears 3 times, so only 2 occurrences are kept. 
 The element 2 appears 2 times, so both occurrences are kept. 
 The element 3 appears 1 time, so it is kept. 
 

 Thus, the resulting array is `[1, 1, 2, 2, 3]`.

### Example 2
- **Input:** `nums = [1,2,3], k = 1`
- **Output:** `[1,2,3]`
- **Explanation:** All elements are distinct and already appear at most once, so the array remains unchanged.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Limit Occurrences in Sorted Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,1,1,2,2,3], k = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[1,1,2,2,3]`.
4. **Verification:** Each element can appear at most 2 times. 

 
 The element 1 appears 3 times, so only 2 occurrences are kept. 
 The element 2 appears 2 times, so both occurrences are kept. 
 The element 3 appears 1 time, so it is kept. 
 

 Thus, the resulting array is `[1, 1, 2, 2, 3]`.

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
    def limitOccurrences(self, nums, k):
        w = 0
        for x in nums:
            if w < k or nums[w - k] != x:
                nums[w] = x
                w += 1
        return nums[:w]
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
- [26. Remove Duplicates from Sorted Array](../../0001-0500/0026-remove-duplicates-from-sorted-array/)
- [33. Search in Rotated Sorted Array](../../0001-0500/0033-search-in-rotated-sorted-array/)
- [34. Find First and Last Position of Element in Sorted Array](../../0001-0500/0034-find-first-and-last-position-of-element-in-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/limit-occurrences-in-sorted-array/)
