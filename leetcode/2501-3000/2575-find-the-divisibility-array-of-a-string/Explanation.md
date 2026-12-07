# LeetCode 2575: Find the Divisibility Array of a String

**LeetCode Problem #2575 — Find the Divisibility Array of a String**
Solve LeetCode Find the Divisibility Array of a String using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Find the Divisibility Array of a String |
| LeetCode | #2575 |
| Difficulty | Medium |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a **0-indexed** string `word` of length `n` consisting of digits, and a positive integer `m`.

The **divisibility array** `div` of `word` is an integer array of length `n` such that:

`div[i] = 1` if the **numeric value** of `word[0,...,i]` is divisible by `m`, or 
 `div[i] = 0` otherwise.

Return* the divisibility array of** *`word`.

## Constraints
- `1 <= n <= 10^5`
- ` word.length == n `
- ` word ` consists of digits from `0` to `9`
- ` 1 <= m <= 10^9 `

## Examples
### Example 1
- **Input:** `word = "998244353", m = 3`
- **Output:** `[1,1,0,0,0,1,1,0,0]`
- **Explanation:** There are only 4 prefixes that are divisible by 3: "9", "99", "998244", and "9982443".

### Example 2
- **Input:** `word = "1010", m = 10`
- **Output:** `[0,1,0,1]`
- **Explanation:** There are only 2 prefixes that are divisible by 10: "10", and "1010".

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Find the Divisibility Array of a String**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `word = "998244353", m = 3`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `[1,1,0,0,0,1,1,0,0]`.
4. **Verification:** There are only 4 prefixes that are divisible by 3: "9", "99", "998244", and "9982443".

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
from typing import List

class Solution:
    def divisibilityArray(self, word: str, m: int) -> List[int]:
        rem = 0
        res = []
        for ch in word:
            rem = (rem * 10 + int(ch)) % m
            res.append(1 if rem == 0 else 0)
        return res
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
- [2108. Find First Palindromic String in the Array](../../2001-2500/2108-find-first-palindromic-string-in-the-array/)
- [28. Find the Index of the First Occurrence in a String](../../0001-0500/0028-find-the-index-of-the-first-occurrence-in-a-string/)
- [34. Find First and Last Position of Element in Sorted Array](../../0001-0500/0034-find-first-and-last-position-of-element-in-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/find-the-divisibility-array-of-a-string/)
