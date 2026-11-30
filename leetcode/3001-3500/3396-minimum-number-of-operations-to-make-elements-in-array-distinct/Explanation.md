# LeetCode 3396: Minimum Number of Operations to Make Elements in Array Distinct

**LeetCode Problem #3396 — Minimum Number of Operations to Make Elements in Array Distinct**
Solve LeetCode Minimum Number of Operations to Make Elements in Array Distinct using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Number of Operations to Make Elements in Array Distinct |
| LeetCode | #3396 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`. You need to ensure that the elements in the array are **distinct**. To achieve this, you can perform the following operation any number of times:

Remove 3 elements from the beginning of the array. If the array has fewer than 3 elements, remove all remaining elements.

**Note** that an empty array is considered to have distinct elements. Return the **minimum** number of operations needed to make the elements in the array distinct.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,2,3,4,2,3,3,5,7]`
- **Output:** `2`
- **Explanation:** In the first operation, the first 3 elements are removed, resulting in the array `[4, 2, 3, 3, 5, 7]`. 
 In the second operation, the next 3 elements are removed, resulting in the array `[3, 5, 7]`, which has distinct elements. 
 

 Therefore, the answer is 2.

### Example 2
- **Input:** `nums = [4,5,6,4,4]`
- **Output:** `2`
- **Explanation:** In the first operation, the first 3 elements are removed, resulting in the array `[4, 4]`. 
 In the second operation, all remaining elements are removed, resulting in an empty array. 
 

 Therefore, the answer is 2.

### Example 3
- **Input:** `nums = [6,7,8,9]`
- **Output:** `0`
- **Explanation:** The array already contains distinct elements. Therefore, the answer is 0.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Number of Operations to Make Elements in Array Distinct**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,2,3,4,2,3,3,5,7]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** In the first operation, the first 3 elements are removed, resulting in the array `[4, 2, 3, 3, 5, 7]`. 
 In the second operation, the next 3 elements are removed, resulting in the array `[3, 5, 7]`, which has distinct elements. 
 

 Therefore, the answer is 2.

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
    def minimumOperations(self, nums: List[int]) -> int:
        seen = set()
        s = len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                s = i + 1  
                break
            seen.add(nums[i])
        else:
            s = 0
        return (s + 2) // 3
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
- [2654. Minimum Number of Operations to Make All Array Elements Equal to 1](../../2501-3000/2654-minimum-number-of-operations-to-make-all-array-elements-equal-to-1/)
- [2602. Minimum Operations to Make All Array Elements Equal](../../2501-3000/2602-minimum-operations-to-make-all-array-elements-equal/)
- [3191. Minimum Operations to Make Binary Array Elements Equal to One I](../../3001-3500/3191-minimum-operations-to-make-binary-array-elements-equal-to-one-i/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-make-elements-in-array-distinct/)
