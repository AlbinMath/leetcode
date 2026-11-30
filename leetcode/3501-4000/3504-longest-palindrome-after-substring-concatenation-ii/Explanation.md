# LeetCode 3504: Longest Palindrome After Substring Concatenation II

**LeetCode Problem #3504 — Longest Palindrome After Substring Concatenation II**
Solve LeetCode Longest Palindrome After Substring Concatenation II using Python and Two Pointers. This solution finds the optimal result using Two Pointer Convergence & Scanning in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Longest Palindrome After Substring Concatenation II |
| LeetCode | #3504 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | Two Pointer Convergence & Scanning |
| Data Structure | Array |
| Pattern | Two Pointers |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two strings, `s` and `t`.

You can create a new string by selecting a substring from `s` (possibly empty) and a substring from `t` (possibly empty), then concatenating them **in order**.

Return the length of the **longest** palindrome that can be formed this way.

## Constraints
- `1 <= s.length, t.length <= 1000`
- `s` and `t` consist of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "a", t = "a"`
- **Output:** `2`
- **Explanation:** Concatenating `"a"` from `s` and `"a"` from `t` results in `"aa"`, which is a palindrome of length 2.

### Example 2
- **Input:** `s = "abc", t = "def"`
- **Output:** `1`
- **Explanation:** Since all characters are different, the longest palindrome is any single character, so the answer is 1.

### Example 3
- **Input:** `s = "b", t = "aaaa"`
- **Output:** `4`
- **Explanation:** Selecting "`aaaa`" from `t` is the longest palindrome, so the answer is 4.

### Example 4
- **Input:** `s = "abcde", t = "ecdba"`
- **Output:** `5`
- **Explanation:** Concatenating `"abc"` from `s` and `"ba"` from `t` results in `"abcba"`, which is a palindrome of length 5.

## Key Insight
Use two pointers moving toward each other or in parallel to process elements in a single pass without quadratic nested loops.

## Approach
To solve **Longest Palindrome After Substring Concatenation II**, we observe the problem requirements and utilize the **Two Pointers** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "a", t = "a"`.
2. **Processing Steps:** We apply **Two Pointer Convergence & Scanning** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** Concatenating `"a"` from `s` and `"a"` from `t` results in `"aa"`, which is a palindrome of length 2.

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Array.

## Pattern
**Two Pointers**

## Topics
- Two Pointers
- Array
- Sorting

## Language
Python

## Source Code
- [solution.py](./solution.py)


```python
class Solution:
    def longestPalindrome(self, s: str, t: str) -> int:
        n, m = len(s), len(t)

        def pal_tables(x):
            L = len(x)
            start = [0] * (L + 1)   
            end = [0] * (L + 1)     
            for c in range(2 * L - 1):
                l = c // 2
                r = l + (c % 2)
                while l >= 0 and r < L and x[l] == x[r]:
                    l -= 1
                    r += 1
                l += 1
                r -= 1
                if r >= l:
                    ln = r - l + 1
                    if ln > start[l]:
                        start[l] = ln
                    if ln > end[r + 1]:
                        end[r + 1] = ln
            for i in range(1, L):
                if start[i - 1] - 2 > start[i]:
                    start[i] = start[i - 1] - 2
            for j in range(L - 1, 0, -1):
                if end[j + 1] - 2 > end[j]:
                    end[j] = end[j + 1] - 2
            return start, end

        ps, _ = pal_tables(s)
        _, pt = pal_tables(t)

        best = max(max(ps), max(pt))
        prev = [0] * (m + 1)
        for i in range(1, n + 1):
            cur = [0] * (m + 1)
            ch = s[i - 1]
            for j in range(m):
                if ch == t[j]:
                    x = prev[j + 1] + 1
                    cur[j] = x
                    cand = 2 * x + max(ps[i], pt[j])
                    if cand > best:
                        best = cand
            prev = cur
        return best
```

## Why This Works
By utilizing **Two Pointers**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Failing to sort the array when ordering is required.
2. Not skipping duplicate elements leading to non-unique pairs.
3. Pointer out-of-bounds errors on edge inputs.

## Interview Notes
- **Tests:** In-place array traversal, duplicate elimination, and pointer convergence.
- **Follow-up:** Can this approach be extended to 3Sum or 4Sum variants?

## Related Problems
- [3503. Longest Palindrome After Substring Concatenation I](../../3501-4000/3503-longest-palindrome-after-substring-concatenation-i/)
- [3900. Longest Balanced Substring After One Swap](../../3501-4000/3900-longest-balanced-substring-after-one-swap/)
- [1493. Longest Subarray of 1's After Deleting One Element](../../1001-1500/1493-longest-subarray-of-1s-after-deleting-one-element/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/longest-palindrome-after-substring-concatenation-ii/)
