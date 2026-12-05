# LeetCode 2544: Alternating Digit Sum

**LeetCode Problem #2544 — Alternating Digit Sum**
Solve LeetCode Alternating Digit Sum using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Alternating Digit Sum |
| LeetCode | #2544 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a positive integer `n`. Each digit of `n` has a sign according to the following rules:

The **most significant digit** is assigned a **positive** sign. 
 Each other digit has an opposite sign to its adjacent digits.

Return *the sum of all digits with their corresponding sign*.

## Constraints
- `1 <= n <= 10^9`

## Examples
### Example 1
- **Input:** `n = 521`
- **Output:** `4`
- **Explanation:** (+5) + (-2) + (+1) = 4.

### Example 2
- **Input:** `n = 111`
- **Output:** `1`
- **Explanation:** (+1) + (-1) + (+1) = 1.

### Example 3
- **Input:** `n = 886996`
- **Output:** `0`
- **Explanation:** (+8) + (-8) + (+6) + (-9) + (+9) + (-6) = 0.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Alternating Digit Sum**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 521`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** (+5) + (-2) + (+1) = 4.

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
    def alternateDigitSum(self, n: int) -> int:
        return sum(int(d) if i % 2 == 0 else -int(d) for i, d in enumerate(str(n)))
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
- [1911. Maximum Alternating Subsequence Sum](../../1501-2000/1911-maximum-alternating-subsequence-sum/)
- [3509. Maximum Product of Subsequences With an Alternating Sum Equal to K](../../3501-4000/3509-maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/)
- [3695. Maximize Alternating Sum Using Swaps](../../3501-4000/3695-maximize-alternating-sum-using-swaps/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/alternating-digit-sum/)
