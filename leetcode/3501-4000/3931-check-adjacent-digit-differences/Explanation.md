# LeetCode 3931: Check Adjacent Digit Differences

**LeetCode Problem #3931 — Check Adjacent Digit Differences**
Solve LeetCode Check Adjacent Digit Differences using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Check Adjacent Digit Differences |
| LeetCode | #3931 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` consisting of digits.

Return `true` if the **absolute difference** between every pair of **adjacent** digits is at most 2, otherwise return `false`.

The absolute difference between `a` and `b` is defined as `abs(a - b)`.

## Constraints
- `2 <= s.length <= 100`
- `s` consists only of digits.

## Examples
### Example 1
- **Input:** `s = "132"`
- **Output:** `true`
- **Explanation:** The absolute difference between digits at `s[0]` and `s[1]` is `abs(1 - 3) = 2`. 
 The absolute difference between digits at `s[1]` and `s[2]` is `abs(3 - 2) = 1`. 
 Since both differences are at most 2, the answer is true.

### Example 2
- **Input:** `s = "129"`
- **Output:** `false`
- **Explanation:** The absolute difference between digits at `s[0]` and `s[1]` is `abs(1 - 2) = 1`. 
 The absolute difference between digits at `s[1]` and `s[2]` is `abs(2 - 9) = 7`, which is greater than 2. 
 Therefore, the answer is false.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Check Adjacent Digit Differences**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "132"`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The absolute difference between digits at `s[0]` and `s[1]` is `abs(1 - 3) = 2`. 
 The absolute difference between digits at `s[1]` and `s[2]` is `abs(3 - 2) = 1`. 
 Since both differences are at most 2, the answer is true.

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
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        for i in range(len(s) - 1):
            if abs(int(s[i]) - int(s[i + 1])) > 2:
                return False
        return True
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
- [2283. Check if Number Has Equal Digit Count and Digit Value](../../2001-2500/2283-check-if-number-has-equal-digit-count-and-digit-value/)
- [3622. Check Divisibility by Digit Sum and Product](../../3501-4000/3622-check-divisibility-by-digit-sum-and-product/)
- [3153. Sum of Digit Differences of All Pairs](../../3001-3500/3153-sum-of-digit-differences-of-all-pairs/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/check-adjacent-digit-differences/)
