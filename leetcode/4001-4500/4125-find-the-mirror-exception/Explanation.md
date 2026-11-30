# LeetCode 4125: Find the Mirror Exception

**LeetCode Problem #4125 — Find the Mirror Exception**
Solve LeetCode Find the Mirror Exception using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Mirror Exception |
| LeetCode | #4125 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

An integer in `nums` is a **Mirror Exception** if reversing its digits (ignoring leading zeros) produces an integer that is not in `nums`.

Return the **value** of the Mirror Exception, or -1 if none exists.

It is guaranteed that **at most** one **distinct** value in `nums` is a Mirror Exception, even if it appears multiple times.

## Constraints
- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- It is guaranteed that **at most** one **distinct **value in nums is a Mirror Exception.

## Examples
### Example 1
- **Input:** `nums = [19,18,18,18,91]`
- **Output:** `18`
- **Explanation:** The distinct integers in `nums` are 18, 19, and 91. 
 The reverse of 19 is 91, which is present in `nums`. 
 The reverse of 91 is 19, which is present in `nums`. 
 The reverse of 18 is 81, which is not present in `nums`. 
 Therefore, 18 is the Mirror Exception.

### Example 2
- **Input:** `nums = [7]`
- **Output:** `-1`
- **Explanation:** The reverse of 7 is 7 itself, which is present in `nums`. 
 Therefore, no Mirror Exception exists, and we return -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Mirror Exception**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [19,18,18,18,91]`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `18`.
4. **Verification:** The distinct integers in `nums` are 18, 19, and 91. 
 The reverse of 19 is 91, which is present in `nums`. 
 The reverse of 91 is 19, which is present in `nums`. 
 The reverse of 18 is 81, which is not present in `nums`. 
 Therefore, 18 is the Mirror Exception.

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
    def findMirrorException(self, nums):
        s = set(nums)
        for x in nums:
            if int(str(x)[::-1]) not in s:
                return x
        return -1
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
- [3412. Find Mirror Score of a String](../../3001-3500/3412-find-mirror-score-of-a-string/)
- [28. Find the Index of the First Occurrence in a String](../../0001-0500/0028-find-the-index-of-the-first-occurrence-in-a-string/)
- [34. Find First and Last Position of Element in Sorted Array](../../0001-0500/0034-find-first-and-last-position-of-element-in-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-mirror-exception/)
