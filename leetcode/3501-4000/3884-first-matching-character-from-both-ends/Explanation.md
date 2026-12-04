# LeetCode 3884: First Matching Character From Both Ends

**LeetCode Problem #3884 — First Matching Character From Both Ends**
Solve LeetCode First Matching Character From Both Ends using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | First Matching Character From Both Ends |
| LeetCode | #3884 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` of length `n` consisting of lowercase English letters.

Return the smallest index `i` such that `s[i] == s[n - i - 1]`.

If no such index exists, return -1.

## Constraints
- `1 <= n == s.length <= 100`
- `s` consists of lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "abcacbd"`
- **Output:** `1`
- **Explanation:** At index `i = 1`, `s[1]` and `s[5]` are both `'b'`. 

 No smaller index satisfies the condition, so the answer is 1.

### Example 2
- **Input:** `s = "abc"`
- **Output:** `1`
- **Explanation:** ​​​​​​​At index `i = 1`, the two compared positions coincide, so both characters are `'b'`. 

 No smaller index satisfies the condition, so the answer is 1.

### Example 3
- **Input:** `s = "abcdab"`
- **Output:** `-1`
- **Explanation:** ​​​​​​​For every index `i`, the characters at positions `i` and `n - i - 1` are different. 

 Therefore, no valid index exists, so the answer is -1.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **First Matching Character From Both Ends**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "abcacbd"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** At index `i = 1`, `s[1]` and `s[5]` are both `'b'`. 

 No smaller index satisfies the condition, so the answer is 1.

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
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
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
- [387. First Unique Character in a String](../../0001-0500/0387-first-unique-character-in-a-string/)
- [2516. Take K of Each Character From Left and Right](../../2501-3000/2516-take-k-of-each-character-from-left-and-right/)
- [1786. Number of Restricted Paths From First to Last Node](../../1501-2000/1786-number-of-restricted-paths-from-first-to-last-node/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/first-matching-character-from-both-ends/)
