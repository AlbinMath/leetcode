# LeetCode 3448: Count Substrings Divisible By Last Digit

**LeetCode Problem #3448 — Count Substrings Divisible By Last Digit**
Solve LeetCode Count Substrings Divisible By Last Digit using Python and Math & Logic. This solution finds the optimal result using Mathematical Simulation & Modular Arithmetic in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Substrings Divisible By Last Digit |
| LeetCode | #3448 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Mathematical Simulation & Modular Arithmetic |
| Data Structure | Primitive Types |
| Pattern | Math & Logic |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` consisting of digits.

Return the **number** of substrings of `s` **divisible** by their **non-zero** last digit.

**Note**: A substring may contain leading zeros.

## Constraints
- `1 <= s.length <= 10^5`
- `s` consists of digits only.

## Examples
### Example 1
- **Input:** `s = "12936"`
- **Output:** `11`
- **Explanation:** Substrings `"29"`, `"129"`, `"293"` and `"2936"` are not divisible by their last digit. There are 15 substrings in total, so the answer is `15 - 4 = 11`.

### Example 2
- **Input:** `s = "5701283"`
- **Output:** `18`
- **Explanation:** Substrings `"01"`, `"12"`, `"701"`, `"012"`, `"128"`, `"5701"`, `"7012"`, `"0128"`, `"57012"`, `"70128"`, `"570128"`, and `"701283"` are all divisible by their last digit. Additionally, all substrings that are just 1 non-zero digit are divisible by themselves. Since there are 6 such digits, the answer is `12 + 6 = 18`.

### Example 3
- **Input:** `s = "1010101010"`
- **Output:** `25`
- **Explanation:** Only substrings that end with digit `'1'` are divisible by their last digit. There are 25 such substrings.

## Key Insight
Leverage **Math & Logic** with **Primitive Types** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Substrings Divisible By Last Digit**, we observe the problem requirements and utilize the **Math & Logic** technique. We iterate through the inputs using **Mathematical Simulation & Modular Arithmetic**, leveraging a **Primitive Types** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Primitive Types**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "12936"`.
2. **Processing Steps:** We apply **Mathematical Simulation & Modular Arithmetic** using our **Primitive Types**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `11`.
4. **Verification:** Substrings `"29"`, `"129"`, `"293"` and `"2936"` are not divisible by their last digit. There are 15 substrings in total, so the answer is `15 - 4 = 11`.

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
    def countSubstrings(self, s: str) -> int:
        cnt = [None] + [[0] * d for d in range(1, 10)]
        res = 0
        for ch in s:
            x = int(ch)
            for d in range(1, 10):
                old = cnt[d]
                new = [0] * d
                for r in range(d):
                    if old[r]:
                        new[(r * 10 + x) % d] += old[r]
                new[x % d] += 1
                cnt[d] = new
            if x:
                res += cnt[x][0]
        return res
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
- [696. Count Binary Substrings](../../0501-1000/0696-count-binary-substrings/)
- [828. Count Unique Characters of All Substrings of a Given String](../../0501-1000/0828-count-unique-characters-of-all-substrings-of-a-given-string/)
- [1638. Count Substrings That Differ by One Character](../../1501-2000/1638-count-substrings-that-differ-by-one-character/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-substrings-divisible-by-last-digit/)
