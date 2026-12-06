# LeetCode 3844: Longest Almost-Palindromic Substring

**LeetCode Problem #3844 — Longest Almost-Palindromic Substring**
Solve LeetCode Longest Almost-Palindromic Substring using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Almost-Palindromic Substring |
| LeetCode | #3844 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` consisting of lowercase English letters.

A substring is **almost-palindromic** if it becomes a palindrome after removing **exactly** one character from it.

Return an integer denoting the length of the **longest** **almost-palindromic** substring in `s`.

## Constraints
- `2 <= s.length <= 2500`
- `s` consists of only lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abca"`
- **Output:** `4`
- **Explanation:** Choose the substring "

### Example 2
- **Input:** `s = "abba"`
- **Output:** `4`
- **Explanation:** Choose the substring "

### Example 3
- **Input:** `s = "zzabba"`
- **Output:** `5`
- **Explanation:** Choose the substring "z

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Longest Almost-Palindromic Substring**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abca"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `4`.
4. **Verification:** Choose the substring "

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Array / General**

## Topics
- Array

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        ans = 1

        def grow(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        for c in range(2 * n - 1):
            a, b = c // 2, c // 2 + (c & 1)
            a, b = grow(a, b)
            if a > b:          
                a, b = c // 2 + 1, c // 2   
            ans = max(ans, b - a + 1)
            if a > 0 or b < n - 1:
                ans = max(ans, b - a + 2)
            l, r = a - 1, b + 1
            if l >= 0 and r < n:
                x, y = grow(l - 1, r)
                ans = max(ans, y - x + 1)
                x, y = grow(l, r + 1)
                ans = max(ans, y - x + 1)
        return ans
```

## Why This Works
By utilizing **Array / General**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Missing edge cases (empty inputs, boundary limits, negative values).
2. Off-by-one errors in loop conditions.
3. TLE due to suboptimal data structure choices.

## Interview Notes
- **Tests:** Fundamental DSA concepts, problem analysis, and edge-case handling.
- **Follow-up:** How would you scale this solution for large input streams?

## Related Problems
- [5. Longest Palindromic Substring](../../0001-0500/0005-longest-palindromic-substring/)
- [3. Longest Substring Without Repeating Characters](../../0001-0500/0003-longest-substring-without-repeating-characters/)
- [395. Longest Substring with At Least K Repeating Characters](../../0001-0500/0395-longest-substring-with-at-least-k-repeating-characters/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-almost-palindromic-substring/)
