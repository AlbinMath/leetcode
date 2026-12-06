# LeetCode 4117: Minimum Range After Sum Operations

**LeetCode Problem #4117 — Minimum Range After Sum Operations**
Solve LeetCode Minimum Range After Sum Operations using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Range After Sum Operations |
| LeetCode | #4117 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given three integers `a`, `b`, and `c`.

You may perform the following operation **any** number of times (including zero):

Choose one of the three integers and **replace** it with the sum of the other two integers. The other two integers remain unchanged.

The **range** of three integers is defined as the difference between the **maximum value** and the **minimum value**.

Return the **minimum range** that can be obtained after performing the operation any number of times.

## Constraints
- `1 <= a, b, c <= 100`

## Examples
### Example 1
- **Input:** `a = 9, b = 2, c = 5`
- **Output:** `5`
- **Explanation:** One sequence of operations which results in the minimum range is as follows: 

 
 Set `a` to `b + c = 2 + 5 = 7`. The three integers are now `a = 7`, `b = 2`, `c = 5`. 
 The range of the three integers is `max(7, 2, 5) - min(7, 2, 5) = 7 - 2 = 5`.

### Example 2
- **Input:** `a = 5, b = 7, c = 6`
- **Output:** `2`
- **Explanation:** Without doing any operations, the range of the three integers is `max(5, 7, 6) - min(5, 7, 6) = 7 - 5 = 2`.

### Example 3
- **Input:** `a = 3, b = 3, c = 3`
- **Output:** `0`
- **Explanation:** Without doing any operations, the range of the three integers is `max(3, 3, 3) - min(3, 3, 3) = 3 - 3 = 0`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Range After Sum Operations**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `a = 9, b = 2, c = 5`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** One sequence of operations which results in the minimum range is as follows: 

 
 Set `a` to `b + c = 2 + 5 = 7`. The three integers are now `a = 7`, `b = 2`, `c = 5`. 
 The range of the three integers is `max(7, 2, 5) - min(7, 2, 5) = 7 - 2 = 5`.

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
    def minRange(self, a: int, b: int, c: int) -> int:
        x, y, z = sorted((a, b, c))
        return min(z - x, y)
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
- [2160. Minimum Sum of Four Digit Number After Splitting Digits](../../2001-2500/2160-minimum-sum-of-four-digit-number-after-splitting-digits/)
- [2918. Minimum Equal Sum of Two Arrays After Replacing Zeros](../../2501-3000/2918-minimum-equal-sum-of-two-arrays-after-replacing-zeros/)
- [3223. Minimum Length of String After Operations](../../3001-3500/3223-minimum-length-of-string-after-operations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-range-after-sum-operations/)
