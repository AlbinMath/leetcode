# LeetCode 2520: Count the Digits That Divide a Number

**LeetCode Problem #2520 — Count the Digits That Divide a Number**
Solve LeetCode Count the Digits That Divide a Number using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count the Digits That Divide a Number |
| LeetCode | #2520 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
Given an integer `num`, return *the number of digits in `num` that divide *`num`.

An integer `val` divides `nums` if `nums % val == 0`.

## Constraints
- `1 <= num <= 10^9`
- `num` does not contain `0` as one of its digits.

## Examples
### Example 1
- **Input:** `num = 7`
- **Output:** `1`
- **Explanation:** 7 divides itself, hence the answer is 1.

### Example 2
- **Input:** `num = 121`
- **Output:** `2`
- **Explanation:** 121 is divisible by 1, but not 2. Since 1 occurs twice as a digit, we return 2.

### Example 3
- **Input:** `num = 1248`
- **Output:** `4`
- **Explanation:** 1248 is divisible by all of its digits, hence the answer is 4.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count the Digits That Divide a Number**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `num = 7`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** 7 divides itself, hence the answer is 1.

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
    def countDigits(self, num: int) -> int:
        return sum(num % int(d) == 0 for d in str(num))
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
- [2147. Number of Ways to Divide a Long Corridor](../../2001-2500/2147-number-of-ways-to-divide-a-long-corridor/)
- [2406. Divide Intervals Into Minimum Number of Groups](../../2001-2500/2406-divide-intervals-into-minimum-number-of-groups/)
- [2493. Divide Nodes Into the Maximum Number of Groups](../../2001-2500/2493-divide-nodes-into-the-maximum-number-of-groups/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-the-digits-that-divide-a-number/)
