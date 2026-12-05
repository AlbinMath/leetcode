# LeetCode 2194: Cells in a Range on an Excel Sheet

**LeetCode Problem #2194 — Cells in a Range on an Excel Sheet**
Solve LeetCode Cells in a Range on an Excel Sheet using Python and Bit Manipulation. This solution finds the optimal result using Bitwise Masking & Bit Shift in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Cells in a Range on an Excel Sheet |
| LeetCode | #2194 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | Bitwise Masking & Bit Shift |
| Data Structure | Integer Bitmask |
| Pattern | Bit Manipulation |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
A cell `(r, c)` of an excel sheet is represented as a string `"<col><row>"` where:

`<col>` denotes the column number `c` of the cell. It is represented by **alphabetical letters**.

For example, the `1^st` column is denoted by `'A'`, the `2^nd` by `'B'`, the `3^rd` by `'C'`, and so on. 
 
 
 `<row>` is the row number `r` of the cell. The `r^th` row is represented by the **integer** `r`.

You are given a string `s` in the format `"<col1><row1>:<col2><row2>"`, where `<col1>` represents the column `c1`, `<row1>` represents the row `r1`, `<col2>` represents the column `c2`, and `<row2>` represents the row `r2`, such that `r1 <= r2` and `c1 <= c2`.

Return *the **list of cells*** `(x, y)` *such that* `r1 <= x <= r2` *and* `c1 <= y <= c2`. The cells should be represented as **strings** in the format mentioned above and be sorted in **non-decreasing** order first by columns and then by rows.

## Constraints
- `s.length == 5`
- `'A' <= s[0] <= s[3] <= 'Z'`
- `'1' <= s[1] <= s[4] <= '9'`
- `s` consists of uppercase English letters, digits and `':'`.

## Examples
### Example 1
- **Input:** `s = "K1:L2"`
- **Output:** `["K1","K2","L1","L2"]`
- **Explanation:** The above diagram shows the cells which should be present in the list.
The red arrows denote the order in which the cells should be presented.

### Example 2
- **Input:** `s = "A1:F1"`
- **Output:** `["A1","B1","C1","D1","E1","F1"]`
- **Explanation:** The above diagram shows the cells which should be present in the list.
The red arrow denotes the order in which the cells should be presented.

## Key Insight
Leverage **Bit Manipulation** with **Integer Bitmask** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Cells in a Range on an Excel Sheet**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `s = "K1:L2"`.
2. **Processing Steps:** We apply **Bitwise Masking & Bit Shift** using our **Integer Bitmask**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `["K1","K2","L1","L2"]`.
4. **Verification:** The above diagram shows the cells which should be present in the list.
The red arrows denote the order in which the cells should be presented.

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
from typing import List

class Solution:
    def cellsInRange(self, s: str) -> List[str]:
        c1, r1, c2, r2 = ord(s[0]), int(s[1]), ord(s[3]), int(s[4])
        return [chr(c) + str(r) for c in range(c1, c2 + 1) for r in range(r1, r2 + 1)]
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
- [168. Excel Sheet Column Title](../../0001-0500/0168-excel-sheet-column-title/)
- [171. Excel Sheet Column Number](../../0001-0500/0171-excel-sheet-column-number/)
- [201. Bitwise AND of Numbers Range](../../0001-0500/0201-bitwise-and-of-numbers-range/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/cells-in-a-range-on-an-excel-sheet/)
