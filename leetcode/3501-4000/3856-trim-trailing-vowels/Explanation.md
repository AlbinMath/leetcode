# LeetCode 3856: Trim Trailing Vowels

**LeetCode Problem #3856 — Trim Trailing Vowels**
Solve LeetCode Trim Trailing Vowels using Python and Binary Search. This solution finds the optimal result using Modified Binary Search in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Trim Trailing Vowels |
| LeetCode | #3856 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Modified Binary Search |
| Data Structure | Sorted Array |
| Pattern | Binary Search |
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
Exploit sorted ordering or monotonic properties to eliminate half of the search space at each step in $O(\log n)$ time.

## Approach
To solve **Trim Trailing Vowels**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "idea"`.
2. **Processing Steps:** We apply **Modified Binary Search** using our **Sorted Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"id"`.
4. **Verification:** Removing "id

## Complexity Analysis
- **Time Complexity:** O(n) — The algorithm processes input elements in optimal amortized time.
- **Space Complexity:** O(1) — Memory footprint corresponds to auxiliary storage for Sorted Array.

## Pattern
**Binary Search**

## Topics
- Binary Search
- Divide and Conquer
- Search Space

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
By utilizing **Binary Search**, each element is processed efficiently, ensuring optimal performance while avoiding unnecessary re-computations.

## Common Mistakes
1. Applying standard binary search without accounting for array rotation or duplicates.
2. Off-by-one errors when updating boundary pointers (`left = mid + 1` vs `right = mid - 1`).
3. Integer overflow during midpoint calculation (use `mid = left + (right - left) // 2`).

## Interview Notes
- **Tests:** Logarithmic search space reduction, boundary handling, and invariant preservation.
- **Follow-up:** How does performance change if the array contains duplicate elements?

## Related Problems
- [345. Reverse Vowels of a String](../../0001-0500/0345-reverse-vowels-of-a-string/)
- [1220. Count Vowels Permutation](../../1001-1500/1220-count-vowels-permutation/)
- [1371. Find the Longest Substring Containing Vowels in Even Counts](../../1001-1500/1371-find-the-longest-substring-containing-vowels-in-even-counts/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/trim-trailing-vowels/)
