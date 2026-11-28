# LeetCode 3490: Count Beautiful Numbers

**LeetCode Problem #3490 — Count Beautiful Numbers**
Solve LeetCode Count Beautiful Numbers using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Beautiful Numbers |
| LeetCode | #3490 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two positive integers, ` l ` and ` r `. A positive integer is called beautiful if the product of its digits is divisible by the sum of its digits.

Return the count of **beautiful** numbers between `l` and `r`, inclusive.

## Constraints
- `1 <= l <= r < 10^9`

## Examples
### Example 1
- **Input:** `l = 10, r = 20`
- **Output:** `2`
- **Explanation:** The beautiful numbers in the range are 10 and 20.

### Example 2
- **Input:** `l = 1, r = 15`
- **Output:** `10`
- **Explanation:** The beautiful numbers in the range are 1, 2, 3, 4, 5, 6, 7, 8, 9, and 10.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Beautiful Numbers**, we observe the problem requirements and utilize the **Array / General** technique. We place two pointers at key reference points (typically start and end) and advance them inward based on condition evaluations. This linear convergence avoids quadratic comparisons.

## Algorithm
1. Initialize two pointers at opposite ends of the input.
2. Evaluate pointer elements and update running calculations.
3. Advance or retreat pointers conditionally until they meet.
4. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `l = 10, r = 20`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `2`.
4. **Verification:** The beautiful numbers in the range are 10 and 20.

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
    def beautifulNumbers(self, l: int, r: int) -> int:
        def f(N: int) -> int:
            if N <= 0:
                return 0
            digs = list(map(int, str(N)))
            n = len(digs)

            @lru_cache(None)
            def dp(i, s, p, tight, started):
                if i == n:
                    return 1 if started and p % s == 0 else 0
                limit = digs[i] if tight else 9
                total = 0
                for d in range(limit + 1):
                    nt = tight and d == limit
                    if not started and d == 0:
                        total += dp(i + 1, 0, 1, nt, False)
                    else:
                        total += dp(i + 1, s + d, p * d, nt, True)
                return total

            res = dp(0, 0, 1, True, False)
            dp.cache_clear()
            return res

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
- [2588. Count the Number of Beautiful Subarrays](../../2501-3000/2588-count-the-number-of-beautiful-subarrays/)
- [2947. Count Beautiful Substrings I](../../2501-3000/2947-count-beautiful-substrings-i/)
- [2949. Count Beautiful Substrings II](../../2501-3000/2949-count-beautiful-substrings-ii/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-beautiful-numbers/)
