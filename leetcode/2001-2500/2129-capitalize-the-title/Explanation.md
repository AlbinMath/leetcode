# LeetCode 2129: Capitalize the Title

**LeetCode Problem #2129 — Capitalize the Title**
Solve LeetCode Capitalize the Title using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Capitalize the Title |
| LeetCode | #2129 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given a string `title` consisting of one or more words separated by a single space, where each word consists of English letters. **Capitalize** the string by changing the capitalization of each word such that:

If the length of the word is `1` or `2` letters, change all letters to lowercase. 
 Otherwise, change the first letter to uppercase and the remaining letters to lowercase.

Return *the **capitalized** *`title`.

## Constraints
- `1 <= title.length <= 100`
- `title` consists of words separated by a single space without any leading or trailing spaces.
- Each word consists of uppercase and lowercase English letters and is **non-empty**.

## Examples
### Example 1
- **Input:** `title = "capiTalIze tHe titLe"`
- **Output:** `"Capitalize The Title"`
- **Explanation:** Since all the words have a length of at least 3, the first letter of each word is uppercase, and the remaining letters are lowercase.

### Example 2
- **Input:** `title = "First leTTeR of EACH Word"`
- **Output:** `"First Letter of Each Word"`
- **Explanation:** The word "of" has length 2, so it is all lowercase.
The remaining words have a length of at least 3, so the first letter of each remaining word is uppercase, and the remaining letters are lowercase.

### Example 3
- **Input:** `title = "i lOve leetcode"`
- **Output:** `"i Love Leetcode"`
- **Explanation:** The word "i" has length 1, so it is lowercase.
The remaining words have a length of at least 3, so the first letter of each remaining word is uppercase, and the remaining letters are lowercase.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Capitalize the Title**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `title = "capiTalIze tHe titLe"`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"Capitalize The Title"`.
4. **Verification:** Since all the words have a length of at least 3, the first letter of each word is uppercase, and the remaining letters are lowercase.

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
    def capitalizeTitle(self, title: str) -> str:
        res = []
        for word in title.split():
            word = word.lower()
            if len(word) > 2:
                word = word[0].upper() + word[1:]
            res.append(word)
        return " ".join(res)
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
- [168. Excel Sheet Column Title](../../0001-0500/0168-excel-sheet-column-title/)
- [5. Longest Palindromic Substring](../../0001-0500/0005-longest-palindromic-substring/)
- [26. Remove Duplicates from Sorted Array](../../0001-0500/0026-remove-duplicates-from-sorted-array/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/capitalize-the-title/)
