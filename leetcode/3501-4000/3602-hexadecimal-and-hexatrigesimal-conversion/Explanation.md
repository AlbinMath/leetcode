# LeetCode 3602: Hexadecimal and Hexatrigesimal Conversion

**LeetCode Problem #3602 — Hexadecimal and Hexatrigesimal Conversion**
Solve LeetCode Hexadecimal and Hexatrigesimal Conversion using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Hexadecimal and Hexatrigesimal Conversion |
| LeetCode | #3602 |
| Difficulty | Easy |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given an integer `n`.

Return the concatenation of the **hexadecimal** representation of `n^2` and the **hexatrigesimal** representation of `n^3`.

A **hexadecimal** number is defined as a base-16 numeral system that uses the digits `0 &ndash; 9` and the uppercase letters `A - F` to represent values from 0 to 15.

A **hexatrigesimal** number is defined as a base-36 numeral system that uses the digits `0 &ndash; 9` and the uppercase letters `A - Z` to represent values from 0 to 35.

## Constraints
- `1 <= n <= 1000`

## Examples
### Example 1
- **Input:** `n = 13`
- **Output:** `"A91P1"`
- **Explanation:** `n^2 = 13 * 13 = 169`. In hexadecimal, it converts to `(10 * 16) + 9 = 169`, which corresponds to `"A9"`. 
 `n^3 = 13 * 13 * 13 = 2197`. In hexatrigesimal, it converts to `(1 * 36^2) + (25 * 36) + 1 = 2197`, which corresponds to `"1P1"`. 
 Concatenating both results gives `"A9" + "1P1" = "A91P1"`.

### Example 2
- **Input:** `n = 36`
- **Output:** `"5101000"`
- **Explanation:** `n^2 = 36 * 36 = 1296`. In hexadecimal, it converts to `(5 * 16^2) + (1 * 16) + 0 = 1296`, which corresponds to `"510"`. 
 `n^3 = 36 * 36 * 36 = 46656`. In hexatrigesimal, it converts to `(1 * 36^3) + (0 * 36^2) + (0 * 36) + 0 = 46656`, which corresponds to `"1000"`. 
 Concatenating both results gives `"510" + "1000" = "5101000"`.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Hexadecimal and Hexatrigesimal Conversion**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 13`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `"A91P1"`.
4. **Verification:** `n^2 = 13 * 13 = 169`. In hexadecimal, it converts to `(10 * 16) + 9 = 169`, which corresponds to `"A9"`. 
 `n^3 = 13 * 13 * 13 = 2197`. In hexatrigesimal, it converts to `(1 * 36^2) + (25 * 36) + 1 = 2197`, which corresponds to `"1P1"`. 
 Concatenating both results gives `"A9" + "1P1" = "A91P1"`.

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
    def concatHex36(self, n: int) -> str:
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        def to_base(x, b):
            if x == 0:
                return "0"
            res = []
            while x:
                res.append(digits[x % b])
                x //= b
            return "".join(reversed(res))

        return to_base(n * n, 16) + to_base(n * n * n, 36)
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
- [405. Convert a Number to Hexadecimal](../../0001-0500/0405-convert-a-number-to-hexadecimal/)
- [6. Zigzag Conversion](../../0001-0500/0006-zigzag-conversion/)
- [3497. Analyze Subscription Conversion ](../../3001-3500/3497-analyze-subscription-conversion/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/hexadecimal-and-hexatrigesimal-conversion/)
