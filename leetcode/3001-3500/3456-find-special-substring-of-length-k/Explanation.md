# LeetCode 3456: Find Special Substring of Length K

**LeetCode Problem #3456 — Find Special Substring of Length K**
Solve LeetCode Find Special Substring of Length K using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find Special Substring of Length K |
| LeetCode | #3456 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` and an integer `k`.

Determine if there exists a substring of length **exactly** `k` in `s` that satisfies the following conditions:

The substring consists of **only one distinct character** (e.g., `"aaa"` or `"bbb"`). 
 If there is a character **immediately before** the substring, it must be different from the character in the substring. 
 If there is a character **immediately after** the substring, it must also be different from the character in the substring.

Return `true` if such a substring exists. Otherwise, return `false`.

## Constraints
- `1 <= k <= s.length <= 100`
- `s` consists of lowercase English letters only.

## Examples
### Example 1
- **Input:** `s = "aaabaaa", k = 3`
- **Output:** `true`
- **Explanation:** The substring `s[4..6] == "aaa"` satisfies the conditions. 

 
 It has a length of 3. 
 All characters are the same. 
 The character before `"aaa"` is `'b'`, which is different from `'a'`. 
 There is no character after `"aaa"`.

### Example 2
- **Input:** `s = "abc", k = 2`
- **Output:** `false`
- **Explanation:** There is no substring of length 2 that consists of one distinct character and satisfies the conditions.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find Special Substring of Length K**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "aaabaaa", k = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `true`.
4. **Verification:** The substring `s[4..6] == "aaa"` satisfies the conditions. 

 
 It has a length of 3. 
 All characters are the same. 
 The character before `"aaa"` is `'b'`, which is different from `'a'`. 
 There is no character after `"aaa"`.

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
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        n = len(s)
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            if j - i == k:
                return True
            i = j
        return False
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
- [2981. Find Longest Special Substring That Occurs Thrice I](../../2501-3000/2981-find-longest-special-substring-that-occurs-thrice-i/)
- [2982. Find Longest Special Substring That Occurs Thrice II](../../2501-3000/2982-find-longest-special-substring-that-occurs-thrice-ii/)
- [2099. Find Subsequence of Length K With the Largest Sum](../../2001-2500/2099-find-subsequence-of-length-k-with-the-largest-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-special-substring-of-length-k/)
