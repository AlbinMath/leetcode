# LeetCode 3519: Count Numbers with Non-Decreasing Digits 

**LeetCode Problem #3519 — Count Numbers with Non-Decreasing Digits **
Solve LeetCode Count Numbers with Non-Decreasing Digits  using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Numbers with Non-Decreasing Digits  |
| LeetCode | #3519 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two integers, `l` and `r`, represented as strings, and an integer `b`. Return the count of integers in the inclusive range `[l, r]` whose digits are in **non-decreasing** order when represented in base `b`.

An integer is considered to have **non-decreasing** digits if, when read from left to right (from the most significant digit to the least significant digit), each digit is greater than or equal to the previous one.

Since the answer may be too large, return it **modulo** `10^9 + 7`.

## Constraints
- ` 1 <= l.length <= r.length <= 100 `
- `2 <= b <= 10`
- `l` and `r` consist only of digits.
- The value represented by `l` is less than or equal to the value represented by `r`.
- `l` and `r` do not contain leading zeros.

## Examples
### Example 1
- **Input:** `l = "23", r = "28", b = 8`
- **Output:** `3`
- **Explanation:** The numbers from 23 to 28 in base 8 are: 27, 30, 31, 32, 33, and 34. 
 Out of these, 27, 33, and 34 have non-decreasing digits. Hence, the output is 3.

### Example 2
- **Input:** `l = "2", r = "7", b = 2`
- **Output:** `2`
- **Explanation:** The numbers from 2 to 7 in base 2 are: 10, 11, 100, 101, 110, and 111. 
 Out of these, 11 and 111 have non-decreasing digits. Hence, the output is 2.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Numbers with Non-Decreasing Digits **, we observe the problem requirements and utilize the **Math & Logic** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `l = "23", r = "28", b = 8`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The numbers from 23 to 28 in base 8 are: 27, 30, 31, 32, 33, and 34. 
 Out of these, 27, 33, and 34 have non-decreasing digits. Hence, the output is 3.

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
from math import comb

class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        MOD = 10**9 + 7

        def to_base(n):
            digits = []
            while n:
                digits.append(n % b)
                n //= b
            return digits[::-1]

        def f(n):
            if n <= 0:
                return 0
            d = to_base(n)
            m = len(d)
            total = 0

            for k in range(1, m):
                total += comb(k + b - 2, k)

            prev = 1
            ok = True
            for i in range(m):
                lo = prev
                for c in range(lo, d[i]):
                    rem = m - i - 1
                    total += comb(rem + b - c - 1, rem)
                if d[i] < prev:
                    ok = False
                    break
                prev = d[i]
            if ok:
                total += 1
            return total

        return (f(int(r)) - f(int(l) - 1)) % MOD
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
- [357. Count Numbers with Unique Digits](../../0001-0500/0357-count-numbers-with-unique-digits/)
- [3420. Count Non-Decreasing Subarrays After K Operations](../../3001-3500/3420-count-non-decreasing-subarrays-after-k-operations/)
- [3883. Count Non Decreasing Arrays With Given Digit Sums](../../3501-4000/3883-count-non-decreasing-arrays-with-given-digit-sums/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-numbers-with-non-decreasing-digits/)
