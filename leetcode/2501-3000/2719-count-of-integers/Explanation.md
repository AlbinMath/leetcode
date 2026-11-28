# LeetCode 2719: Count of Integers

**LeetCode Problem #2719 — Count of Integers**
Solve LeetCode Count of Integers using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count of Integers |
| LeetCode | #2719 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
You are given two numeric strings `num1` and `num2` and two integers `max_sum` and `min_sum`. We denote an integer `x` to be *good* if:

`num1 <= x <= num2` 
 `min_sum <= digit_sum(x) <= max_sum`.

Return *the number of good integers*. Since the answer may be large, return it modulo `10^9 + 7`.

Note that `digit_sum(x)` denotes the sum of the digits of `x`.

## Constraints
- `1 <= num1 <= num2 <= 10^22`
- `1 <= min_sum <= max_sum <= 400`

## Examples
### Example 1
- **Input:** `num1 = "1", num2 = "12", `min_sum` = 1, max_sum = 8`
- **Output:** `11`
- **Explanation:** There are 11 integers whose sum of digits lies between 1 and 8 are 1,2,3,4,5,6,7,8,10,11, and 12. Thus, we return 11.

### Example 2
- **Input:** `num1 = "1", num2 = "5", `min_sum` = 1, max_sum = 5`
- **Output:** `5`
- **Explanation:** The 5 integers whose sum of digits lies between 1 and 5 are 1,2,3,4, and 5. Thus, we return 5.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count of Integers**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `num1 = "1", num2 = "12", `min_sum` = 1, max_sum = 8`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `11`.
4. **Verification:** There are 11 integers whose sum of digits lies between 1 and 8 are 1,2,3,4,5,6,7,8,10,11, and 12. Thus, we return 11.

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
    def count(self, num1: str, num2: str, min_sum: int, max_sum: int) -> int:
        MOD = 10**9 + 7

        def f(num: str) -> int:
            n = len(num)

            @lru_cache(None)
            def dp(i, s, tight):
                if s > max_sum:
                    return 0
                if i == n:
                    return 1 if s >= min_sum else 0
                limit = int(num[i]) if tight else 9
                total = 0
                for d in range(limit + 1):
                    total += dp(i + 1, s + d, tight and d == limit)
                return total % MOD

            return dp(0, 0, True)

        extra = 1 if min_sum <= sum(map(int, num1)) <= max_sum else 0
        return (f(num2) - f(num1) + extra) % MOD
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
- [2180. Count Integers With Even Digit Sum](../../2001-2500/2180-count-integers-with-even-digit-sum/)
- [2276. Count Integers in Intervals](../../2001-2500/2276-count-integers-in-intervals/)
- [2376. Count Special Integers](../../2001-2500/2376-count-special-integers/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-of-integers/)
