# LeetCode 3856: Trim Trailing Vowels

**LeetCode Problem #3856 — Trim Trailing Vowels**
Solve LeetCode Trim Trailing Vowels using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Trim Trailing Vowels |
| LeetCode | #3856 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `s` that consists of lowercase English letters.

Return the string obtained by removing **all** trailing **vowels** from `s`.

The **vowels** consist of the characters `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

## Constraints
- `1 <= s.length <= 100`
- `s` consists of only lowercase English letters.

## Examples
### Example 1
- **Input:** `s = "idea"`
- **Output:** `"id"`
- **Explanation:** Removing "id

### Example 2
- **Input:** `s = "day"`
- **Output:** `"day"`
- **Explanation:** There are no trailing vowels in the string `"day"`.

### Example 3
- **Input:** `s = "aeiou"`
- **Output:** `""`
- **Explanation:** Removing "

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Trim Trailing Vowels**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "idea"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"id"`.
4. **Verification:** Removing "id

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
    def trimTrailingVowels(self, s: str) -> str:
        return s.rstrip("aeiou")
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
- [669. Trim a Binary Search Tree](../../0501-1000/0669-trim-a-binary-search-tree/)
- [172. Factorial Trailing Zeroes](../../0001-0500/0172-factorial-trailing-zeroes/)
- [2245. Maximum Trailing Zeros in a Cornered Path](../../2001-2500/2245-maximum-trailing-zeros-in-a-cornered-path/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/trim-trailing-vowels/)
