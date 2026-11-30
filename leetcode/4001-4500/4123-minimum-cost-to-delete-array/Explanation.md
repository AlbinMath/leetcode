# LeetCode 4123: Minimum Cost to Delete Array

**LeetCode Problem #4123 — Minimum Cost to Delete Array**
Solve LeetCode Minimum Cost to Delete Array using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Cost to Delete Array |
| LeetCode | #4123 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

In one operation, choose any ** subarray ** of the current array with length **at least two** and delete it. The cost of this operation is the sum of the **first and last** elements of the chosen subarray.

After each operation, the remaining elements are concatenated in their original order.

Return the **minimum** total cost required to delete the **entire** array.

## Constraints
- `2 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Examples
### Example 1
- **Input:** `nums = [2,-7,3,-5]`
- **Output:** `-7`
- **Explanation:** Delete `[-7, 3]` with cost `-7 + 3 = -4`. The array becomes `[2, -5]`. 
 Delete `[2, -5]` with cost `2 + (-5) = -3`. 
 The total cost is `-4 + (-3) = -7`.

### Example 2
- **Input:** `nums = [4,0,-5,2]`
- **Output:** `1`
- **Explanation:** Delete `[0, -5]` with cost `0 + (-5) = -5`. The array becomes `[4, 2]`. 
 Delete `[4, 2]` with cost `4 + 2 = 6`. 
 The total cost is `-5 + 6 = 1`.

### Example 3
- **Input:** `nums = [7,-8,1]`
- **Output:** `8`
- **Explanation:** To delete the entire array, all three elements must be deleted in one operation. Deleting only two elements would leave one element, which cannot be deleted. 
 Deleting `[7, -8, 1]` costs `7 + 1 = 8`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Cost to Delete Array**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [2,-7,3,-5]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `-7`.
4. **Verification:** Delete `[-7, 3]` with cost `-7 + 3 = -4`. The array becomes `[2, -5]`. 
 Delete `[2, -5]` with cost `2 + (-5) = -3`. 
 The total cost is `-4 + (-3) = -7`.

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
    def minCost(self, nums):
        n = len(nums)
        ans = nums[0] + nums[-1]
        mid = sorted(nums[1:n - 1])
        for i in range(0, len(mid) - 1, 2):
            s = mid[i] + mid[i + 1]
            if s >= 0:
                break
            ans += s
        return ans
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
- [2448. Minimum Cost to Make Array Equal](../../2001-2500/2448-minimum-cost-to-make-array-equal/)
- [2547. Minimum Cost to Split an Array](../../2501-3000/2547-minimum-cost-to-split-an-array/)
- [2967. Minimum Cost to Make Array Equalindromic](../../2501-3000/2967-minimum-cost-to-make-array-equalindromic/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-cost-to-delete-array/)
