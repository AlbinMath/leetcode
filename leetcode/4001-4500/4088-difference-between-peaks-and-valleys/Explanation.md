# LeetCode 4088: Difference Between Peaks and Valleys

**LeetCode Problem #4088 — Difference Between Peaks and Valleys**
Solve LeetCode Difference Between Peaks and Valleys using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Difference Between Peaks and Valleys |
| LeetCode | #4088 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of length `n`.

An index `i` is called a **peak** if **all** of the following conditions hold:

`0 < i < n - 1` 
 `nums[i] > nums[i - 1]` 
 `nums[i] > nums[i + 1]`

An index `i` is called a **valley** if **all** of the following conditions hold:

`0 < i < n - 1` 
 `nums[i] < nums[i - 1]` 
 `nums[i] < nums[i + 1]`

Return an integer denoting the **difference** between the sum of all peak values and the sum of all valley values.

## Constraints
- `3 <= n == nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Examples
### Example 1
- **Input:** `nums = [1,5,2,4,1,3,0]`
- **Output:** `9`
- **Explanation:** The peak values are `nums[1] = 5`, `nums[3] = 4`, and `nums[5] = 3`. 
 The valley values are `nums[2] = 2` and `nums[4] = 1`. 
 The difference between the sum of the peak values and the sum of the valley values is `(5 + 4 + 3) - (2 + 1) = 9`. Hence, the answer is 9.

### Example 2
- **Input:** `nums = [-5,-6,-1,-2,5,3,2]`
- **Output:** `12`
- **Explanation:** The peak values are `nums[2] = -1` and `nums[4] = 5`. 
 The valley values are `nums[1] = -6` and `nums[3] = -2`. 
 The difference between the sum of the peak values and the sum of the valley values is `(-1 + 5) - (-6 + (-2)) = 12`. Hence, the answer is 12.

### Example 3
- **Input:** `nums = [6,5,2,5,5,3,6]`
- **Output:** `-5`
- **Explanation:** There are no peak values in the array. 
 The valley values are `nums[2] = 2` and `nums[5] = 3`. 
 The difference between the sum of the peak values and the sum of the valley values is `(0) - (2 + 3) = -5`. Hence, the answer is -5.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Difference Between Peaks and Valleys**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [1,5,2,4,1,3,0]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `9`.
4. **Verification:** The peak values are `nums[1] = 5`, `nums[3] = 4`, and `nums[5] = 3`. 
 The valley values are `nums[2] = 2` and `nums[4] = 1`. 
 The difference between the sum of the peak values and the sum of the valley values is `(5 + 4 + 3) - (2 + 1) = 9`. Hence, the answer is 9.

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
    def peakValleyDifference(self, nums: list[int]) -> int:
        diff = 0
        for i in range(1, len(nums) - 1):
            if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
                diff += nums[i]
            elif nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
                diff -= nums[i]
        return diff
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
- [1026. Maximum Difference Between Node and Ancestor](../../1001-1500/1026-maximum-difference-between-node-and-ancestor/)
- [1509. Minimum Difference Between Largest and Smallest Value in Three Moves](../../1501-2000/1509-minimum-difference-between-largest-and-smallest-value-in-three-moves/)
- [1913. Maximum Product Difference Between Two Pairs](../../1501-2000/1913-maximum-product-difference-between-two-pairs/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/difference-between-peaks-and-valleys/)
