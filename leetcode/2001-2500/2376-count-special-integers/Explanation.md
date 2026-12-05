# LeetCode 2376: Count Special Integers

**LeetCode Problem #2376 — Count Special Integers**
Solve LeetCode Count Special Integers using Python and Array / General. This solution finds the optimal result using In-Place Array Traversal & Index Mapping in O(n) time.

## Problem Information
| Property | Value |
|---|---|
| Problem | Count Special Integers |
| LeetCode | #2376 |
| Difficulty | Hard |
| Language | Python |
| Algorithm | In-Place Array Traversal & Index Mapping |
| Data Structure | Array |
| Pattern | Array / General |
| Time Complexity | O(n) |
| Space Complexity | O(1) |

## Problem Statement
We call a positive integer **special** if all of its digits are **distinct**.

Given a **positive** integer `n`, return *the number of special integers that belong to the interval *`[1, n]`.

## Constraints
- `1 <= n <= 2 * 10^9`

## Examples
### Example 1
- **Input:** `n = 20`
- **Output:** `19`
- **Explanation:** All the integers from 1 to 20, except 11, are special. Thus, there are 19 special integers.

### Example 2
- **Input:** `n = 5`
- **Output:** `5`
- **Explanation:** All the integers from 1 to 5 are special.

### Example 3
- **Input:** `n = 135`
- **Output:** `110`
- **Explanation:** There are 110 integers from 1 to 135 that are special.
Some of the integers that are not special are: 22, 114, and 131.

## Key Insight
Leverage **Array / General** with **Array** to process inputs efficiently and achieve optimal time and space complexity.

## Approach
To solve **Count Special Integers**, we observe the problem requirements and utilize the **Array / General** technique. We iterate through the inputs using **In-Place Array Traversal & Index Mapping**, leveraging a **Array** to efficiently manage state and achieve optimal complexity.

## Algorithm
1. Initialize state variables and the **Array**.
2. Iterate through elements, applying the transformation or evaluation logic.
3. Validate boundary conditions and return the final computed result.

## Example Walkthrough
1. **Input State:** We begin with `n = 20`.
2. **Processing Steps:** We apply **In-Place Array Traversal & Index Mapping** using our **Array**:
   - Initialize the state according to the problem setup.
   - Trace intermediate operations and invariant checks.
3. **Result:** Arrive at the expected output `19`.
4. **Verification:** All the integers from 1 to 20, except 11, are special. Thus, there are 19 special integers.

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
    def countSpecialNumbers(self, n: int) -> int:
        digits = list(map(int, str(n)))
        m = len(digits)

        def perm(a, b):
            r = 1
            for t in range(b):
                r *= a - t
            return r

        res = 0
        for L in range(1, m):
            res += 9 * perm(9, L - 1)

        used = set()
        for i, d in enumerate(digits):
            for x in range(1 if i == 0 else 0, d):
                if x not in used:
                    res += perm(10 - i - 1, m - i - 1)
            if d in used:
                break
            used.add(d)
        else:
            res += 1 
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
- [2180. Count Integers With Even Digit Sum](../../2001-2500/2180-count-integers-with-even-digit-sum/)
- [2276. Count Integers in Intervals](../../2001-2500/2276-count-integers-in-intervals/)
- [2442. Count Number of Distinct Integers After Reverse Operations](../../2001-2500/2442-count-number-of-distinct-integers-after-reverse-operations/)

## LeetCode
[View problem on LeetCode](https://leetcode.com/problems/count-special-integers/)
