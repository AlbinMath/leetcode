# LeetCode 2264: Largest 3-Same-Digit Number in String

**LeetCode Problem #2264 — Largest 3-Same-Digit Number in String**
Solve LeetCode Largest 3-Same-Digit Number in String using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Largest 3-Same-Digit Number in String |
| LeetCode | #2264 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `num` representing a large integer. An integer is **good** if it meets the following conditions:

It is a **substring** of `num` with length `3`. 
 It consists of only one unique digit.

Return *the **maximum good **integer as a **string** or an empty string *`""`* if no such integer exists*.

A **substring** is a contiguous sequence of characters within a string. 
 There may be **leading zeroes** in `num` or a good integer.

## Constraints
- `3 <= num.length <= 1000`
- `num` only consists of digits.

## Examples
### Example 1
- **Input:** `num = "6`
- **Output:** `"777"`
- **Explanation:** There are two distinct good integers: "777" and "333".
"777" is the largest, so we return "777".

### Example 2
- **Input:** `num = "23`
- **Output:** `"000"`
- **Explanation:** "000" is the only good integer.

### Example 3
- **Input:** `num = "42352338"`
- **Output:** `""`
- **Explanation:** No substring of length 3 consists of only one unique digit. Therefore, there are no good integers.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Largest 3-Same-Digit Number in String**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `num = "6`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"777"`.
4. **Verification:** There are two distinct good integers: "777" and "333".
"777" is the largest, so we return "777".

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
    def largestGoodInteger(self, num: str) -> str:
        best = ""
        for i in range(len(num) - 2):
            if num[i] == num[i + 1] == num[i + 2]:
                best = max(best, num[i:i + 3])
        return best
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
- [1796. Second Largest Digit in a String](../../1501-2000/1796-second-largest-digit-in-a-string/)
- [2231. Largest Number After Digit Swaps by Parity](../../2001-2500/2231-largest-number-after-digit-swaps-by-parity/)
- [1903. Largest Odd Number in String](../../1501-2000/1903-largest-odd-number-in-string/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/largest-3-same-digit-number-in-string/)
