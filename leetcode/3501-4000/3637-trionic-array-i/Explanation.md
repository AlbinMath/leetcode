# LeetCode 3637: Trionic Array I

**LeetCode Problem #3637 — Trionic Array I**
Solve LeetCode Trionic Array I using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Trionic Array I |
| LeetCode | #3637 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array nums of length n .

An array is trionic if there exist indices 0 < p < q < n &minus; 1 such that:

nums[0...p] is **strictly** increasing, 
 nums[p...q] is **strictly** decreasing, 
 nums[q...n &minus; 1] is **strictly** increasing.

Return true if nums is trionic, otherwise return false .

## Constraints
- 3 <= n <= 100
- -1000 <= nums[i] <= 1000

## Examples
### Example 1
- **Input:** `nums = [1,3,5,4,2,6]`
- **Output:** `true`
- **Explanation:** Pick p = 2 , q = 4 : 

 
 nums[0...2] = [1, 3, 5] is strictly increasing ( 1 < 3 < 5 ). 
 nums[2...4] = [5, 4, 2] is strictly decreasing ( 5 > 4 > 2 ). 
 nums[4...5] = [2, 6] is strictly increasing ( 2 < 6 ).

### Example 2
- **Input:** `nums = [2,1,3]`
- **Output:** `false`
- **Explanation:** There is no way to pick `p` and `q` to form the required three segments.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Trionic Array I**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,3,5,4,2,6]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** Pick p = 2 , q = 4 : 

 
 nums[0...2] = [1, 3, 5] is strictly increasing ( 1 < 3 < 5 ). 
 nums[2...4] = [5, 4, 2] is strictly decreasing ( 5 > 4 > 2 ). 
 nums[4...5] = [2, 6] is strictly increasing ( 2 < 6 ).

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
    def isTrionic(self, nums):
        n = len(nums)
        i = 0
        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1
        p = i
        if p == 0:
            return False

        while i + 1 < n and nums[i] > nums[i + 1]:
            i += 1
        q = i
        if q == p:
            return False

        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1
        return i > q and i == n - 1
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
- [3640. Trionic Array II](../../3501-4000/3640-trionic-array-ii/)
- [26. Remove Duplicates from Sorted Array](../../0001-0500/0026-remove-duplicates-from-sorted-array/)
- [33. Search in Rotated Sorted Array](../../0001-0500/0033-search-in-rotated-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/trionic-array-i/)
