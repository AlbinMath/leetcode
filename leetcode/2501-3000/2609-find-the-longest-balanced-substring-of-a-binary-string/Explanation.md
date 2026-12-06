# LeetCode 2609: Find the Longest Balanced Substring of a Binary String

**LeetCode Problem #2609 — Find the Longest Balanced Substring of a Binary String**
Solve LeetCode Find the Longest Balanced Substring of a Binary String using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Longest Balanced Substring of a Binary String |
| LeetCode | #2609 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a binary string `s` consisting only of zeroes and ones.

A substring of `s` is considered balanced if** all zeroes are before ones** and the number of zeroes is equal to the number of ones inside the substring. Notice that the empty substring is considered a balanced substring.

Return *the length of the longest balanced substring of *`s`.

A substring is a contiguous sequence of characters within a string.

## Constraints
- `1 <= s.length <= 50`
- `'0' <= s[i] <= '1'`

## Examples
### Example 1
- **Input:** `s = "01000111"`
- **Output:** `6`
- **Explanation:** The longest balanced substring is "000111", which has length 6.

### Example 2
- **Input:** `s = "00111"`
- **Output:** `4`
- **Explanation:** The longest balanced substring is "0011", which has length 4.

### Example 3
- **Input:** `s = "111"`
- **Output:** `0`
- **Explanation:** There is no balanced substring except the empty substring, so the answer is 0.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Longest Balanced Substring of a Binary String**, we observe the problem requirements and utilize the **Bit Manipulation** technique. We employ bitwise operations (`&`, `|`, `^`, `~`, `<<`, `>>`) to directly manipulate bits in constant time without allocating dynamic auxiliary structures.

## Algorithm
1. Apply bitwise masks or shift operators.
2. Accumulate bitwise state to determine final output.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "01000111"`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `6`.
4. **Verification:** The longest balanced substring is "000111", which has length 6.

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
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        zeros = ones = best = 0
        for ch in s:
            if ch == '0':
                if ones > 0:
                    zeros = ones = 0
                zeros += 1
            else:
                ones += 1
                best = max(best, 2 * min(zeros, ones))
        return best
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
- [1371. Find the Longest Substring Containing Vowels in Even Counts](../../1001-1500/1371-find-the-longest-substring-containing-vowels-in-even-counts/)
- [1542. Find Longest Awesome Substring](../../1501-2000/1542-find-longest-awesome-substring/)
- [2730. Find the Longest Semi-Repetitive Substring](../../2501-3000/2730-find-the-longest-semi-repetitive-substring/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-longest-balanced-substring-of-a-binary-string/)
