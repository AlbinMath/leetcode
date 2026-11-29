# LeetCode 3945: Digit Frequency Score

**LeetCode Problem #3945 — Digit Frequency Score**
Solve LeetCode Digit Frequency Score using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Digit Frequency Score |
| LeetCode | #3945 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n`.

The **score** of `n` is defined as the **sum** of `d * freq(d)` over all **distinct** digits `d`, where `freq(d)` denotes the number of times the digit `d` appears in `n`.

Return an integer denoting the score of `n`.

## Constraints
- `1 <= n <= 10^9`

## Examples
### Example 1
- **Input:** `n = 122`
- **Output:** `5`
- **Explanation:** The digit 1 appears 1 time, contributing `1 * 1 = 1`. 
 The digit 2 appears 2 times, contributing `2 * 2 = 4`. 
 Thus, the score of `n` is `1 + 4 = 5`.

### Example 2
- **Input:** `n = 101`
- **Output:** `2`
- **Explanation:** The digit 0 appears 1 time, contributing `0 * 1 = 0`. 
 The digit 1 appears 2 times, contributing `1 * 2 = 2`. 
 Thus, the score of `n` is 2.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Digit Frequency Score**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 122`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `5`.
4. **Verification:** The digit 1 appears 1 time, contributing `1 * 1 = 1`. 
 The digit 2 appears 2 times, contributing `2 * 2 = 4`. 
 Thus, the score of `n` is `1 + 4 = 5`.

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
    def digitFrequencyScore(self, n: int) -> int:
        return sum(int(ch) for ch in str(n))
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
- [2968. Apply Operations to Maximize Frequency Score](../../2501-3000/2968-apply-operations-to-maximize-frequency-score/)
- [4092. Binary Digit Score](../../4001-4500/4092-binary-digit-score/)
- [798. Smallest Rotation with Highest Score](../../0501-1000/0798-smallest-rotation-with-highest-score/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/digit-frequency-score/)
