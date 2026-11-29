# LeetCode 3966: Count Good Integers in a Range

**LeetCode Problem #3966 — Count Good Integers in a Range**
Solve LeetCode Count Good Integers in a Range using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Good Integers in a Range |
| LeetCode | #3966 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given three integers `l`, `r` and `k`.

A number is considered **good** if the **absolute difference** between every pair of **adjacent** digits is **at most** `k`.

Return the number of **good** integers in the range `[l, r]` (inclusive).

The **absolute difference** between values `x` and `y` is defined as `abs(x - y)`.

## Constraints
- `10 <= l <= r <= 10^15`
- `0 <= k <= 9`

## Examples
### Example 1
- **Input:** `l = 10, r = 15, k = 1`
- **Output:** `3`
- **Explanation:** The good integers in the range are 10, 11, and 12. 
 For 10, `abs(1 - 0) = 1`. 
 For 11, `abs(1 - 1) = 0`. 
 For 12, `abs(1 - 2) = 1`. 
 All these differences are at most `k = 1`. Thus, the answer is 3.

### Example 2
- **Input:** `l = 201, r = 204, k = 2`
- **Output:** `2`
- **Explanation:** The good integers in the range are 201 and 202. 
 For 201, `abs(2 - 0) = 2` and `abs(0 - 1) = 1`. 
 For 202, `abs(2 - 0) = 2` and `abs(0 - 2) = 2`. 
 Thus, the answer is 2.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Good Integers in a Range**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `l = 10, r = 15, k = 1`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `3`.
4. **Verification:** The good integers in the range are 10, 11, and 12. 
 For 10, `abs(1 - 0) = 1`. 
 For 11, `abs(1 - 1) = 0`. 
 For 12, `abs(1 - 2) = 1`. 
 All these differences are at most `k = 1`. Thus, the answer is 3.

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
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def f(N):
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            L = len(digs)

            @lru_cache(maxsize=None)
            def go(pos, last, tight, started):
                if pos == L:
                    return 1 if started else 0
                hi = digs[pos] if tight else 9
                total = 0
                for d in range(hi + 1):
                    nt = tight and d == hi
                    if not started:
                        if d == 0:
                            total += go(pos + 1, 0, nt, False)
                        else:
                            total += go(pos + 1, d, nt, True)
                    elif abs(d - last) <= k:
                        total += go(pos + 1, d, nt, True)
                return total

            return go(0, 0, True, False)

        return f(r) - f(l - 1)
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
- [3272. Find the Count of Good Integers](../../3001-3500/3272-find-the-count-of-good-integers/)
- [1893. Check if All the Integers in a Range Are Covered](../../1501-2000/1893-check-if-all-the-integers-in-a-range-are-covered/)
- [2180. Count Integers With Even Digit Sum](../../2001-2500/2180-count-integers-with-even-digit-sum/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-good-integers-in-a-range/)
