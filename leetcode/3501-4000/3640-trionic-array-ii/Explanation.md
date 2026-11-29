# LeetCode 3640: Trionic Array II

**LeetCode Problem #3640 — Trionic Array II**
Solve LeetCode Trionic Array II using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Trionic Array II |
| LeetCode | #3640 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array nums of length n .

A trionic subarray is a contiguous subarray nums[l...r] (with 0 <= l < r < n ) for which there exist indices `l < p < q < r` such that:

nums[l...p] is **strictly** increasing, 
 nums[p...q] is **strictly** decreasing, 
 nums[q...r] is **strictly** increasing.

Return the **maximum** sum of any trionic subarray in nums .

## Constraints
- 4 <= n = nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

## Examples
### Example 1
- **Input:** `nums = [0,-2,-1,-3,0,2,-1]`
- **Output:** `-4`
- **Explanation:** Pick l = 1 , p = 2 , q = 3 , r = 5 : 

 
 nums[l...p] = nums[1...2] = [-2, -1] is strictly increasing ( -2 < -1 ). 
 nums[p...q] = nums[2...3] = [-1, -3] is strictly decreasing ( -1 > -3 ) 
 nums[q...r] = nums[3...5] = [-3, 0, 2] is strictly increasing ( -3 < 0 < 2 ). 
 Sum = `(-2) + (-1) + (-3) + 0 + 2 = -4`.

### Example 2
- **Input:** `nums = [1,4,2,7]`
- **Output:** `14`
- **Explanation:** Pick l = 0 , p = 1 , q = 2 , r = 3 : 

 
 nums[l...p] = nums[0...1] = [1, 4] is strictly increasing ( 1 < 4 ). 
 nums[p...q] = nums[1...2] = [4, 2] is strictly decreasing ( 4 > 2 ). 
 nums[q...r] = nums[2...3] = [2, 7] is strictly increasing ( 2 < 7 ). 
 Sum = `1 + 4 + 2 + 7 = 14`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Trionic Array II**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [0,-2,-1,-3,0,2,-1]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `-4`.
4. **Verification:** Pick l = 1 , p = 2 , q = 3 , r = 5 : 

 
 nums[l...p] = nums[1...2] = [-2, -1] is strictly increasing ( -2 < -1 ). 
 nums[p...q] = nums[2...3] = [-1, -3] is strictly decreasing ( -1 > -3 ) 
 nums[q...r] = nums[3...5] = [-3, 0, 2] is strictly increasing ( -3 < 0 < 2 ). 
 Sum = `(-2) + (-1) + (-3) + 0 + 2 = -4`.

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
    def maxSumTrionic(self, nums):
        NEG = float('-inf')
        a = b = c = NEG
        ans = NEG
        for i in range(1, len(nums)):
            prev, x = nums[i - 1], nums[i]
            if prev < x:
                na = max(a, prev) + x
                nc = max(c, b) + x
                nb = NEG
            elif prev > x:
                nb = max(b, a) + x
                na = NEG
                nc = NEG
            else:
                na = nb = nc = NEG
            a, b, c = na, nb, nc
            if c > ans:
                ans = c
        return int(ans)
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
- [3637. Trionic Array I](../../3501-4000/3637-trionic-array-i/)
- [26. Remove Duplicates from Sorted Array](../../0001-0500/0026-remove-duplicates-from-sorted-array/)
- [33. Search in Rotated Sorted Array](../../0001-0500/0033-search-in-rotated-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/trionic-array-ii/)
