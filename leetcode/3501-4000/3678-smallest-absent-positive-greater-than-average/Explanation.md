# LeetCode 3678: Smallest Absent Positive Greater Than Average

**LeetCode Problem #3678 — Smallest Absent Positive Greater Than Average**
Solve LeetCode Smallest Absent Positive Greater Than Average using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Smallest Absent Positive Greater Than Average |
| LeetCode | #3678 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

Return the **smallest absent positive** integer in `nums` such that it is **strictly greater** than the **average** of all elements in `nums`.

The **average** of an array is defined as the sum of all its elements divided by the number of elements.

## Constraints
- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`​​​​​​​

## Examples
### Example 1
- **Input:** `nums = [3,5]`
- **Output:** `6`
- **Explanation:** The average of `nums` is `(3 + 5) / 2 = 8 / 2 = 4`. 
 The smallest absent positive integer greater than 4 is 6.

### Example 2
- **Input:** `nums = [-1,1,2]`
- **Output:** `3`
- **Explanation:** ​​​​​​​The average of `nums` is `(-1 + 1 + 2) / 3 = 2 / 3 = 0.667`. 
 The smallest absent positive integer greater than 0.667 is 3.

### Example 3
- **Input:** `nums = [4,-1]`
- **Output:** `2`
- **Explanation:** The average of `nums` is `(4 + (-1)) / 2 = 3 / 2 = 1.50`. 
 The smallest absent positive integer greater than 1.50 is 2.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Smallest Absent Positive Greater Than Average**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [3,5]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The average of `nums` is `(3 + 5) / 2 = 8 / 2 = 4`. 
 The smallest absent positive integer greater than 4 is 6.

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
    def smallestAbsent(self, nums):
        s = set(nums)
        x = max(1, sum(nums) // len(nums) + 1)
        while x in s:
            x += 1
        return x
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
- [744. Find Smallest Letter Greater Than Target](../../0501-1000/0744-find-smallest-letter-greater-than-target/)
- [1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold](../../1001-1500/1343-number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)
- [2996. Smallest Missing Integer Greater Than Sequential Prefix Sum](../../2501-3000/2996-smallest-missing-integer-greater-than-sequential-prefix-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/smallest-absent-positive-greater-than-average/)
