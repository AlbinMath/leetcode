# LeetCode 3908: Valid Digit Number

**LeetCode Problem #3908 — Valid Digit Number**
Solve LeetCode Valid Digit Number using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Valid Digit Number |
| LeetCode | #3908 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n` and a digit `x`.

A number is considered **valid** if:

It contains **at least one** occurrence of digit `x`, and 
 It **does not start** with digit `x`.

Return `true` if `n` is **valid**, otherwise return `false`.

## Constraints
- `0 <= n <= 10^5​​​​​​​`
- `0 <= x <= 9`

## Examples
### Example 1
- **Input:** `n = 101, x = 0`
- **Output:** `true`
- **Explanation:** The number contains digit 0 at index 1. It does not start with 0, so it satisfies both conditions. Thus, the answer is `true`​​​​​​​.

### Example 2
- **Input:** `n = 232, x = 2`
- **Output:** `false`
- **Explanation:** The number starts with 2, which violates the condition. Thus, the answer is `false`.

### Example 3
- **Input:** `n = 5, x = 1`
- **Output:** `false`
- **Explanation:** The number does not contain digit 1. Thus, the answer is `false`.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Valid Digit Number**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 101, x = 0`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The number contains digit 0 at index 1. It does not start with 0, so it satisfies both conditions. Thus, the answer is `true`​​​​​​​.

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
    def validDigit(self, n: int, x: int) -> bool:
        s = str(n)
        d = str(x)
        return d in s and s[0] != d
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
- [233. Number of Digit One](../../0001-0500/0233-number-of-digit-one/)
- [2160. Minimum Sum of Four Digit Number After Splitting Digits](../../2001-2500/2160-minimum-sum-of-four-digit-number-after-splitting-digits/)
- [2231. Largest Number After Digit Swaps by Parity](../../2001-2500/2231-largest-number-after-digit-swaps-by-parity/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/valid-digit-number/)
