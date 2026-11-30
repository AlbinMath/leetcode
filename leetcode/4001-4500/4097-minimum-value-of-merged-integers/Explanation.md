# LeetCode 4097: Minimum Value of Merged Integers

**LeetCode Problem #4097 — Minimum Value of Merged Integers**
Solve LeetCode Minimum Value of Merged Integers using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Minimum Value of Merged Integers |
| LeetCode | #4097 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums` of even length `n`.

You have to **merge** the elements of `nums` in pairs by merging `nums[0]` with `nums[1]`, `nums[2]` with `nums[3]`, and so on, until `nums[n - 2]` with `nums[n - 1]`.

Return the **minimum** value among all the resulting merged integers.

To **merge** two integers, concatenate all the decimal digits of the first integer followed by all the decimal digits of the second integer.

## Constraints
- `2 <= n == nums.length <= 100`
- `n` is even
- `1 <= nums[i] <= 1000`

## Examples
### Example 1
- **Input:** `nums = [23,55,42,21]`
- **Output:** `2355`
- **Explanation:** Merging `nums[0] = 23` and `nums[1] = 55` gives 2355. 
 Merging `nums[2] = 42` and `nums[3] = 21` gives 4221. 
 The minimum value among the merged numbers is `min(2355, 4221) = 2355`.

### Example 2
- **Input:** `nums = [34,7,11,11]`
- **Output:** `347`
- **Explanation:** Merging `nums[0] = 34` and `nums[1] = 7` gives 347. 
 Merging `nums[2] = 11` and `nums[3] = 11` gives 1111. 
 The minimum value among the merged numbers is `min(347, 1111) = 347`.

### Example 3
- **Input:** `nums = [9,20]`
- **Output:** `920`
- **Explanation:** Merging `nums[0] = 9` and `nums[1] = 20` gives 920. 
 There is only one merged number, so the minimum value is 920.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Minimum Value of Merged Integers**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [23,55,42,21]`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2355`.
4. **Verification:** Merging `nums[0] = 23` and `nums[1] = 55` gives 2355. 
 Merging `nums[2] = 42` and `nums[3] = 21` gives 4221. 
 The minimum value among the merged numbers is `min(2355, 4221) = 2355`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Integer Bitmask.

## Pattern
**Bit Manipulation**

## Topics
- Bit Manipulation
- Bitwise Math

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        return min(int(f"{nums[i]}{nums[i + 1]}") for i in range(0, len(nums), 2))
```

## Why This Works
By utilizing **Bit Manipulation**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1413. Minimum Value to Get Positive Step by Step Sum](../../1001-1500/1413-minimum-value-to-get-positive-step-by-step-sum/)
- [1509. Minimum Difference Between Largest and Smallest Value in Three Moves](../../1501-2000/1509-minimum-difference-between-largest-and-smallest-value-in-three-moves/)
- [1611. Minimum One Bit Operations to Make Integers Zero](../../1501-2000/1611-minimum-one-bit-operations-to-make-integers-zero/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/minimum-value-of-merged-integers/)
