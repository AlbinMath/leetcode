# LeetCode 3704: Count No-Zero Pairs That Sum to N

**LeetCode Problem #3704 — Count No-Zero Pairs That Sum to N**
Solve LeetCode Count No-Zero Pairs That Sum to N using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count No-Zero Pairs That Sum to N |
| LeetCode | #3704 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
A **no-zero** integer is a **positive** integer that **does not contain the digit** 0 in its decimal representation.

Given an integer `n`, count the number of pairs `(a, b)` where:

`a` and `b` are **no-zero** integers. 
 `a + b = n`

Return an integer denoting the number of such pairs.

## Constraints
- `2 <= n <= 10^15`

## Examples
### Example 1
- **Input:** `n = 2`
- **Output:** `1`
- **Explanation:** The only pair is `(1, 1)`.

### Example 2
- **Input:** `n = 3`
- **Output:** `2`
- **Explanation:** The pairs are `(1, 2)` and `(2, 1)`.

### Example 3
- **Input:** `n = 11`
- **Output:** `8`
- **Explanation:** The pairs are `(2, 9)`, `(3, 8)`, `(4, 7)`, `(5, 6)`, `(6, 5)`, `(7, 4)`, `(8, 3)`, and `(9, 2)`. Note that `(1, 10)` and `(10, 1)` do not satisfy the conditions because 10 contains 0 in its decimal representation.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count No-Zero Pairs That Sum to N**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 2`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `1`.
4. **Verification:** The only pair is `(1, 1)`.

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
from functools import lru_cache

class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digs = list(map(int, str(n)))[::-1]
        L = len(digs)

        @lru_cache(maxsize=None)
        def go(i, carry, aAct, bAct):
            if i == L:
                return 1 if (carry == 0 and not aAct and not bAct) else 0
            nd = digs[i]
            ra = range(1, 10) if aAct else (0,)
            rb = range(1, 10) if bAct else (0,)
            total = 0
            for da in ra:
                for db in rb:
                    s = da + db + carry
                    if s % 10 != nd:
                        continue
                    nc = s // 10
                    for na in ((True, False) if aAct else (False,)):
                        for nb in ((True, False) if bAct else (False,)):
                            total += go(i + 1, nc, na, nb)
            return total

        return go(0, 0, True, True)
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
- [1317. Convert Integer to the Sum of Two No-Zero Integers](../../1001-1500/1317-convert-integer-to-the-sum-of-two-no-zero-integers/)
- [2824. Count Pairs Whose Sum is Less than Target](../../2501-3000/2824-count-pairs-whose-sum-is-less-than-target/)
- [3184. Count Pairs That Form a Complete Day I](../../3001-3500/3184-count-pairs-that-form-a-complete-day-i/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-no-zero-pairs-that-sum-to-n/)
