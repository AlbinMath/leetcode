# LeetCode 3982: Sum of Integers with Maximum Digit Range

**LeetCode Problem #3982 — Sum of Integers with Maximum Digit Range**
Solve LeetCode Sum of Integers with Maximum Digit Range using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Sum of Integers with Maximum Digit Range |
| LeetCode | #3982 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer array `nums`.

The **digit range** of an integer is defined as the difference between its **largest** digit and **smallest** digit.

For example, the digit range of 5724 is `7 - 2 = 5`.

Return the sum of all integers in `nums` whose **digit range** is equal to the **maximum digit range** among all integers in the array.

## Constraints
- `1 <= nums.length <= 100`
- `10 <= nums[i] <= 10^5`

## Examples
### Example 1
- **Input:** `nums = [5724,111,350]`
- **Output:** `6074`
- **Explanation:** `i` 
 `nums[i]` 
 Largest 
 Smallest 
 Digit Range 
 
 
 0 
 5724 
 7 
 2 
 5 
 
 
 1 
 111 
 1 
 1 
 0 
 
 
 2 
 350 
 5 
 0 
 5 
 
 
 

 The maximum digit range is 5. The integers with this digit range are 5724 and 350, so the answer is `5724 + 350 = 6074`.

### Example 2
- **Input:** `nums = [90,900]`
- **Output:** `990`
- **Explanation:** `i` 
 `nums[i]` 
 Largest 
 Smallest 
 Digit Range 
 
 
 0 
 90 
 9 
 0 
 9 
 
 
 1 
 900 
 9 
 0 
 9 
 
 
 

 The maximum digit range is 9. Both integers have this digit range, so the answer is `90 + 900 = 990`.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Sum of Integers with Maximum Digit Range**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `nums = [5724,111,350]`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6074`.
4. **Verification:** `i` 
 `nums[i]` 
 Largest 
 Smallest 
 Digit Range 
 
 
 0 
 5724 
 7 
 2 
 5 
 
 
 1 
 111 
 1 
 1 
 0 
 
 
 2 
 350 
 5 
 0 
 5 
 
 
 

 The maximum digit range is 5. The integers with this digit range are 5724 and 350, so the answer is `5724 + 350 = 6074`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Primitive Types.

## Pattern
**Math & Logic**

## Topics
- Math
- Simulation

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def maxDigitRange(self, nums):
        def rng(x):
            s = str(x)
            return int(max(s)) - int(min(s))

        r = [rng(x) for x in nums]
        m = max(r)
        return sum(x for x, v in zip(nums, r) if v == m)
```

## Why This Works
By utilizing **Math & Logic**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [2554. Maximum Number of Integers to Choose From a Range I](../../2501-3000/2554-maximum-number-of-integers-to-choose-from-a-range-i/)
- [2180. Count Integers With Even Digit Sum](../../2001-2500/2180-count-integers-with-even-digit-sum/)
- [3855. Sum of K-Digit Numbers in a Range](../../3501-4000/3855-sum-of-k-digit-numbers-in-a-range/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/sum-of-integers-with-maximum-digit-range/)
