# LeetCode 4092: Binary Digit Score

**LeetCode Problem #4092 — Binary Digit Score**
Solve LeetCode Binary Digit Score using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Binary Digit Score |
| LeetCode | #4092 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integers `a` and `b`.

Let `s1` and `s2` be the number of ** set bits ** in the binary representations of `a` and `b`, respectively.

The **score** of these integers is defined as follows:

If `s1 >= s2`, the score is `s1 * s2`. 
 Otherwise, the score is `s2 / s1` using integer division.

Return an integer representing the score of `a` and `b`.

## Constraints
- `1 <= a, b <= 100`

## Examples
### Example 1
- **Input:** `a = 14, b = 6`
- **Output:** `6`
- **Explanation:** The binary representation of `a = 14` is `"1110"`, so `s1 = 3`. 
 The binary representation of `b = 6` is `"110"`, so `s2 = 2`. 
 Since `s1 > s2`, the score of `a` and `b` is `s1 * s2 = 3 * 2 = 6`.

### Example 2
- **Input:** `a = 5, b = 15`
- **Output:** `2`
- **Explanation:** The binary representation of `a = 5` is `"101"`, so `s1 = 2`. 
 The binary representation of `b = 15` is `"1111"`, so `s2 = 4`. 
 Since `s1 < s2`, the score of `a` and `b` is `s2 / s1 = 4 / 2 = 2`.

### Example 3
- **Input:** `a = 10, b = 12`
- **Output:** `4`
- **Explanation:** The binary representation of `a = 10` is `"1010"`, so `s1 = 2`. 
 The binary representation of `b = 12` is `"1100"`, so `s2 = 2`. 
 Since `s1 == s2`, the score of `a` and `b` is `s1 * s2 = 2 * 2 = 4`.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Binary Digit Score**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `a = 14, b = 6`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The binary representation of `a = 14` is `"1110"`, so `s1 = 3`. 
 The binary representation of `b = 6` is `"110"`, so `s2 = 2`. 
 Since `s1 > s2`, the score of `a` and `b` is `s1 * s2 = 3 * 2 = 6`.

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
    def calculateScore(self, a: int, b: int) -> int:
        s1 = a.bit_count()
        s2 = b.bit_count()
        return s1 * s2 if s1 >= s2 else s2 // s1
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
- [2155. All Divisions With the Highest Score of a Binary Array](../../2001-2500/2155-all-divisions-with-the-highest-score-of-a-binary-array/)
- [3781. Maximum Score After Binary Swaps](../../3501-4000/3781-maximum-score-after-binary-swaps/)
- [3945. Digit Frequency Score](../../3501-4000/3945-digit-frequency-score/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/binary-digit-score/)
