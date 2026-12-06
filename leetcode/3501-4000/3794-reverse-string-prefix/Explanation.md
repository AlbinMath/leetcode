# LeetCode 3794: Reverse String Prefix

**LeetCode Problem #3794 — Reverse String Prefix**
Solve LeetCode Reverse String Prefix using Python and Prefix Sum. This solution finds the optimal result using Prefix Sum Precomputation in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Reverse String Prefix |
| LeetCode | #3794 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Prefix Sum Precomputation |
| Data Structure | Prefix Array |
| Pattern | Prefix Sum |
| Time Complexity | O(n) |
| Space Complexity | O(n) |

## Problem Statement
You are given a string `s` and an integer `k`.

Reverse the first `k` characters of `s` and return the resulting string.

## Constraints
- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.
- `1 <= k <= s.length`

## Examples
### Example 1
- **Input:** `s = "abcd", k = 2`
- **Output:** `"bacd"`
- **Explanation:** ​​​​​​​ 

 The first `k = 2` characters `"ab"` are reversed to `"ba"`. The final resulting string is `"bacd"`.

### Example 2
- **Input:** `s = "xyz", k = 3`
- **Output:** `"zyx"`
- **Explanation:** The first `k = 3` characters `"xyz"` are reversed to `"zyx"`. The final resulting string is `"zyx"`.

### Example 3
- **Input:** `s = "hey", k = 1`
- **Output:** `"hey"`
- **Explanation:** The first `k = 1` character `"h"` remains unchanged on reversal. The final resulting string is `"hey"`.

## Key Insight
Leverage **Prefix Sum** with **Prefix Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Reverse String Prefix**, we observe the problem requirements and utilize the **Prefix Sum** technique. We iterate through the inputs using **Prefix Sum Precomputation**, leveraging a **Prefix Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Prefix Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abcd", k = 2`.
2. **Processing Steps:** We apply **Prefix Sum Precomputation** using our **Prefix Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"bacd"`.
4. **Verification:** ​​​​​​​ 

 The first `k = 2` characters `"ab"` are reversed to `"ba"`. The final resulting string is `"bacd"`.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(n) — Memory footprint corresponds to auxiliary storage for Prefix Array.

## Pattern
**Prefix Sum**

## Topics
- Prefix Sum
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        return s[:k][::-1] + s[k:]
```

## Why This Works
By utilizing **Prefix Sum**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [1375. Number of Times Binary String Is Prefix-Aligned](../../1001-1500/1375-number-of-times-binary-string-is-prefix-aligned/)
- [1961. Check If String Is a Prefix of Array](../../1501-2000/1961-check-if-string-is-a-prefix-of-array/)
- [2000. Reverse Prefix of Word](../../1501-2000/2000-reverse-prefix-of-word/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/reverse-string-prefix/)
